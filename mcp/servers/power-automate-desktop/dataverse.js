import { createHash, randomUUID } from 'node:crypto';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';

const execFileAsync = promisify(execFile);
const guid = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

export function checkedTarget(dataverseUrl, flowId) {
  let url;
  try { url = new URL(dataverseUrl); } catch { throw new Error('dataverseUrl must be a Dataverse HTTPS org URL'); }
  if (url.protocol !== 'https:' || !/^[a-z0-9-]+\.api\.crm[0-9]*\.dynamics\.com$/i.test(url.hostname) ||
      url.port || url.username || url.password || url.pathname !== '/' || url.search || url.hash) {
    throw new Error('dataverseUrl must be a Dataverse HTTPS org URL');
  }
  if (!guid.test(flowId)) throw new Error('flowId must be a GUID');
  return { baseUrl: url.origin, flowId: flowId.toLowerCase() };
}

export async function azureCliToken(baseUrl) {
  try {
    // Only the validated HTTPS Dataverse origin reaches cmd.exe from tool input.
    const { stdout } = await execFileAsync('cmd.exe', ['/d', '/c', 'az.cmd', 'account', 'get-access-token', '--resource', baseUrl, '-o', 'json'], {
      windowsHide: true,
      timeout: 30000,
      maxBuffer: 1024 * 1024
    });
    const token = JSON.parse(stdout).accessToken;
    if (typeof token !== 'string' || !token) throw new Error();
    return token;
  } catch {
    throw new Error('Azure CLI token unavailable; run az login for the target tenant');
  }
}

const sha256 = text => createHash('sha256').update(text, 'utf8').digest('hex');

function replaceOnce(definition, oldText, newText) {
  if (!oldText || oldText === newText) throw new Error('Provide distinct oldText and newText');
  const parts = definition.split(oldText);
  if (parts.length !== 2) throw new Error('oldText must occur exactly once in the Robin definition');
  return { definition: parts.join(newText), offset: parts[0].length };
}

export function createPadService({ getToken = azureCliToken, request = fetch } = {}) {
  // shortcut: backups live only in memory; persist secure snapshots before production use.
  const changes = new Map();

  async function assertAllowedOrganizationType(baseUrl) {
    const url = `${baseUrl}/api/data/v9.2/RetrieveCurrentOrganization(AccessType=@p1)?@p1=Microsoft.Dynamics.CRM.EndpointAccessType'Default'`;
    let response;
    try {
      response = await request(url, { method: 'GET', signal: AbortSignal.timeout(30000),
        headers: { Authorization: `Bearer ${await getToken(baseUrl)}`, Accept: 'application/json' } });
    } catch { throw new Error('Could not verify Dataverse environment type; write refused'); }
    if (!response.ok) throw new Error('Could not verify Dataverse environment type; write refused');
    let type;
    try { type = (await response.json()).Detail.OrganizationType; } catch { /* fail closed */ }
    if (![5, 6, 12, 13, 'CustomerTest', 'CustomerFreeTest', 'Default', 'Developer'].includes(type)) {
      throw new Error('Dataverse environment type is not allowed for writes; write refused');
    }
  }

  async function call(baseUrl, flowId, method, definition, etag) {
    const url = `${baseUrl}/api/data/v9.2/workflows(${flowId})?$select=name,category,ismanaged,definition,versionnumber`;
    let response;
    try {
      response = await request(url, {
        method,
        signal: AbortSignal.timeout(30000),
        headers: {
          Authorization: `Bearer ${await getToken(baseUrl)}`,
          Accept: 'application/json',
          'MSCRM.IncludeUnpublished': 'true',
          ...(method === 'PATCH' ? { 'Content-Type': 'application/json; charset=utf-8', 'If-Match': etag } : {})
        },
        ...(method === 'PATCH' ? { body: JSON.stringify({ definition }) } : {})
      });
    } catch {
      throw new Error('Dataverse request failed; write outcome may be uncertain');
    }
    if (!response.ok) throw new Error(`Dataverse HTTP ${response.status}`);
    if (method === 'PATCH') return;
    try {
      const flow = await response.json();
      const currentEtag = flow['@odata.etag'];
      if (flow.category !== 6 || flow.ismanaged !== false || typeof flow.definition !== 'string' || !currentEtag) {
        throw new Error('Flow is not an editable PAD workflow');
      }
      return { dataverseUrl: baseUrl, flowId, name: flow.name, category: flow.category, ismanaged: flow.ismanaged,
        versionnumber: flow.versionnumber, etag: currentEtag, definition: flow.definition };
    } catch (error) {
      if (error.message === 'Flow is not an editable PAD workflow') throw error;
      throw new Error('Invalid Dataverse workflow response');
    }
  }

  const read = (dataverseUrl, flowId) => {
    const target = checkedTarget(dataverseUrl, flowId);
    return call(target.baseUrl, target.flowId, 'GET');
  };

  return {
    async read(dataverseUrl, flowId) {
      const flow = await read(dataverseUrl, flowId);
      return { ...flow, sha256: sha256(flow.definition) };
    },
    async preview(dataverseUrl, flowId, oldText, newText) {
      const flow = await read(dataverseUrl, flowId);
      const edited = replaceOnce(flow.definition, oldText, newText);
      return { dataverseUrl: flow.dataverseUrl, flowId: flow.flowId, name: flow.name, expectedEtag: flow.etag,
        beforeSha256: sha256(flow.definition), afterSha256: sha256(edited.definition),
        offset: edited.offset, removed: oldText.slice(0, 100), inserted: newText.slice(0, 100) };
    },
    async apply(dataverseUrl, flowId, oldText, newText, expectedEtag) {
      const flow = await read(dataverseUrl, flowId);
      if (flow.etag !== expectedEtag) throw new Error('ETag changed; preview again before applying');
      const edited = replaceOnce(flow.definition, oldText, newText);
      await assertAllowedOrganizationType(flow.dataverseUrl);
      const changeId = randomUUID();
      changes.set(changeId, { dataverseUrl: flow.dataverseUrl, flowId: flow.flowId, before: flow.definition, after: edited.definition, afterEtag: null });
      try {
        await call(flow.dataverseUrl, flow.flowId, 'PATCH', edited.definition, flow.etag);
      } catch (error) {
        if (error.message === 'Dataverse HTTP 412') changes.delete(changeId);
        throw new Error(`${error.message}${changes.has(changeId) ? `; recovery changeId: ${changeId}` : ''}`);
      }
      let after;
      try {
        after = await read(flow.dataverseUrl, flow.flowId);
      } catch {
        throw new Error(`Write completed but verification failed; recovery changeId: ${changeId}`);
      }
      if (after.definition !== edited.definition) throw new Error(`Written definition was not observed; recovery changeId: ${changeId}`);
      changes.get(changeId).afterEtag = after.etag;
      return { dataverseUrl: flow.dataverseUrl, flowId: flow.flowId, changeId, etag: after.etag, sha256: sha256(after.definition) };
    },
    async restore(changeId) {
      const change = changes.get(changeId);
      if (!change) throw new Error('Unknown or already restored changeId');
      const current = await read(change.dataverseUrl, change.flowId);
      if (current.definition !== change.after || (change.afterEtag && current.etag !== change.afterEtag)) {
        throw new Error('Flow changed since apply; refusing to restore over concurrent work');
      }
      try {
        await assertAllowedOrganizationType(change.dataverseUrl);
        await call(change.dataverseUrl, change.flowId, 'PATCH', change.before, current.etag);
      } catch (error) {
        throw new Error(`${error.message}; restore status uncertain for changeId: ${changeId}`);
      }
      const restored = await read(change.dataverseUrl, change.flowId);
      if (restored.definition !== change.before) throw new Error(`Restore was not verified; changeId: ${changeId}`);
      changes.delete(changeId);
      return { flowId: change.flowId, etag: restored.etag, sha256: sha256(restored.definition), restored: true };
    }
  };
}
