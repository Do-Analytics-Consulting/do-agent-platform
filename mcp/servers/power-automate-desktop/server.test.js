import test from 'node:test';
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';

test('stdio MCP handshake exposes the four PAD tools', async () => {
  const child = spawn(process.execPath, ['server.js'], {
    cwd: import.meta.dirname,
    env: { ...process.env, PAD_DATAVERSE_URL: '', PAD_ALLOWED_FLOW_IDS: '' },
    stdio: ['pipe', 'pipe', 'pipe']
  });
  const responses = new Map();
  child.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'initialize', params: {
    protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'pad-test', version: '0.1.0' }
  } }) + '\n');
  for await (const line of createInterface({ input: child.stdout })) {
    const message = JSON.parse(line);
    if (message.id === 1) {
      assert.equal(message.result.serverInfo.name, 'power-automate-desktop-authoring');
      child.stdin.write(JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized' }) + '\n');
      child.stdin.write(JSON.stringify({ jsonrpc: '2.0', id: 2, method: 'tools/list', params: {} }) + '\n');
    }
    if (message.id === 2) {
      for (const tool of message.result.tools) responses.set(tool.name, tool);
      child.kill();
    }
  }
  assert.deepEqual([...responses.keys()].sort(), ['pad_apply_change', 'pad_preview_change', 'pad_read_flow', 'pad_restore_change']);
  for (const name of ['pad_read_flow', 'pad_preview_change', 'pad_apply_change']) {
    assert.ok(responses.get(name).inputSchema.required.includes('dataverseUrl'));
    const flowIdPattern = new RegExp(responses.get(name).inputSchema.properties.flowId.pattern);
    assert.ok(flowIdPattern.test('d1ca3cbc-bd08-f011-bae3-000d3ac0e541'), `${name} accepts Dataverse GUIDs`);
    assert.ok(flowIdPattern.test('11111111-1111-4111-8111-111111111111'), `${name} still accepts UUIDs`);
    assert.equal(flowIdPattern.test('not-a-guid'), false, `${name} rejects malformed IDs`);
  }
});
