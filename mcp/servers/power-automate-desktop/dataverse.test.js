import test from 'node:test';
import assert from 'node:assert/strict';
import { checkedTarget, createPadService } from './dataverse.js';

const flowId = '11111111-1111-4111-8111-111111111111';
const baseUrl = 'https://example.api.crm2.dynamics.com';

function fixture() {
  const state = { definition: 'Subflow Main\r\nSet X=old\r\nEnd', etag: 1, category: 6, ismanaged: false, orgType: 5, writes: 0 };
  const request = async (url, options) => {
    if (url.includes('RetrieveCurrentOrganization')) return Response.json({ Detail: { OrganizationType: state.orgType } });
    if (options.method === 'PATCH') {
      if (options.headers['If-Match'] !== `W/"${state.etag}"`) return new Response('', { status: 412 });
      state.definition = JSON.parse(options.body).definition;
      state.etag++;
      state.writes++;
      return new Response(null, { status: 204 });
    }
    return Response.json({ name: 'Example PAD flow', category: state.category, ismanaged: state.ismanaged,
      definition: state.definition, versionnumber: state.etag, '@odata.etag': `W/"${state.etag}"` });
  };
  const service = createPadService({ getToken: async () => 'mock-token', request });
  return { state, service, request };
}

test('target is selected per call and validates Dataverse URL and flow GUID', () => {
  assert.deepEqual(checkedTarget(`${baseUrl}/`, flowId.toUpperCase()), { baseUrl, flowId });
  assert.throws(() => checkedTarget('http://localhost', flowId));
  assert.throws(() => checkedTarget('https://org.api.crm2.dynamics.com.evil.test', flowId));
  assert.throws(() => checkedTarget(`${baseUrl}/api/data/v9.2`, flowId));
  assert.throws(() => checkedTarget(baseUrl, 'not-a-guid'));
});

test('preview is read-only; apply and restore round trip with ETags', async () => {
  const { state, service } = fixture();
  const original = state.definition;
  const preview = await service.preview(baseUrl, flowId, 'old', 'new');
  assert.equal(preview.expectedEtag, 'W/"1"');
  assert.equal(state.writes, 0);
  const applied = await service.apply(baseUrl, flowId, 'old', 'new', preview.expectedEtag);
  assert.equal(state.definition, original.replace('old', 'new'));
  assert.equal(applied.etag, 'W/"2"');
  const restored = await service.restore(applied.changeId);
  assert.equal(restored.restored, true);
  assert.equal(state.definition, original);
  assert.equal(state.writes, 2);
  await assert.rejects(service.restore(applied.changeId), /Unknown/);
});

test('rejects ambiguity, stale ETag, invalid ID and managed flows without writes', async () => {
  const { state, service } = fixture();
  await assert.rejects(service.read(baseUrl, 'not-a-guid'), /flowId must be a GUID/);
  await assert.rejects(service.preview(baseUrl, flowId, '\r\n', ' '), /exactly once/);
  await assert.rejects(service.apply(baseUrl, flowId, 'old', 'new', 'W/"0"'), /ETag changed/);
  state.ismanaged = true;
  await assert.rejects(service.read(baseUrl, flowId), /not an editable PAD/);
  assert.equal(state.writes, 0);
});

test('restore refuses concurrent edits', async () => {
  const { state, service } = fixture();
  const applied = await service.apply(baseUrl, flowId, 'old', 'new', 'W/"1"');
  state.definition += '\r\nother editor';
  state.etag++;
  await assert.rejects(service.restore(applied.changeId), /concurrent work/);
  assert.equal(state.writes, 1);
});

test('Dataverse 412 after read does not overwrite a concurrent edit', async () => {
  const { state, request } = fixture();
  const service = createPadService({ getToken: async () => 'mock-token',
    request: async (url, options) => {
      if (options.method === 'PATCH') {
        state.definition += '\r\nother editor';
        state.etag++;
      }
      return request(url, options);
    } });
  await assert.rejects(service.apply(baseUrl, flowId, 'old', 'new', 'W/"1"'), /Dataverse HTTP 412/);
  assert.match(state.definition, /other editor$/);
  assert.equal(state.writes, 0);
});

test('Dataverse HTTP errors reveal only status, not response body', async () => {
  const service = createPadService({ getToken: async () => 'secret',
    request: async () => new Response('secret remote body', { status: 403 }) });
  await assert.rejects(service.read(baseUrl, flowId), error => error.message === 'Dataverse HTTP 403');
});

test('writes allow Default, sandbox and developer types but reject production or unknown types', async () => {
  const { state, service } = fixture();
  state.orgType = 4;
  await assert.rejects(service.apply(baseUrl, flowId, 'old', 'new', 'W/"1"'), /type is not allowed/);
  assert.equal(state.writes, 0);
  state.orgType = 12;
  const applied = await service.apply(baseUrl, flowId, 'old', 'new', 'W/"1"');
  assert.equal(state.writes, 1);
  assert.equal(applied.etag, 'W/"2"');
  state.orgType = 5;
  const sandboxApplied = await service.apply(baseUrl, flowId, 'new', 'old', 'W/"2"');
  assert.equal(state.writes, 2);
  assert.equal(sandboxApplied.etag, 'W/"3"');
  state.orgType = 13;
  const developerApplied = await service.apply(baseUrl, flowId, 'old', 'new', 'W/"3"');
  assert.equal(state.writes, 3);
  assert.equal(developerApplied.etag, 'W/"4"');
  state.orgType = 'Default';
  const namedDefaultApplied = await service.apply(baseUrl, flowId, 'new', 'old', 'W/"4"');
  assert.equal(state.writes, 4);
  assert.equal(namedDefaultApplied.etag, 'W/"5"');
  state.orgType = undefined;
  await assert.rejects(service.apply(baseUrl, flowId, 'old', 'new', 'W/"5"'), /type is not allowed/);
  assert.equal(state.writes, 4);
});

test('consecutive reads use the Dataverse URL supplied by each call', async () => {
  const { request } = fixture();
  const urls = [];
  const service = createPadService({ getToken: async url => { urls.push(url); return 'mock-token'; },
    request: async (url, options) => { urls.push(url); return request(url, options); } });
  const other = 'https://other.api.crm2.dynamics.com';
  await service.read(baseUrl, flowId);
  await service.read(other, flowId);
  assert.ok(urls.includes(baseUrl));
  assert.ok(urls.includes(other));
  assert.ok(urls.some(url => url.startsWith(`${other}/api/data/v9.2/workflows(`)));
});
