import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';
import { pathToFileURL } from 'node:url';
import { createPadService } from './dataverse.js';

export function createServer(service = createPadService()) {
  const server = new McpServer({ name: 'power-automate-desktop-authoring', version: '0.1.0' });
  const result = operation => async args => {
    try {
      return { content: [{ type: 'text', text: JSON.stringify(await operation(args)) }] };
    } catch (error) {
      return { content: [{ type: 'text', text: error.message }], isError: true };
    }
  };
  // Dataverse usa GUIDs no estilo SQL Server (sem bit de versão RFC4122
  // obrigatório) — z.string().uuid() rejeita GUIDs reais do ambiente
  // (ex.: terceiro grupo iniciando em 'f'). z.string().guid() valida o
  // formato hex-com-hífens sem exigir dígito de versão/variante.
  const flowId = z.string().guid();
  const dataverseUrl = z.string().url();
  const oldText = z.string().min(1);
  const newText = z.string();

  server.registerTool('pad_read_flow', {
    description: 'Read a Power Automate Desktop flow Robin definition from the specified Dataverse environment.',
    inputSchema: z.object({ dataverseUrl, flowId })
  }, result(({ dataverseUrl, flowId }) => service.read(dataverseUrl, flowId)));
  server.registerTool('pad_preview_change', {
    description: 'Preview a unique exact text replacement in Robin without writing.',
    inputSchema: z.object({ dataverseUrl, flowId, oldText, newText })
  }, result(({ dataverseUrl, flowId, oldText, newText }) => service.preview(dataverseUrl, flowId, oldText, newText)));
  server.registerTool('pad_apply_change', {
    description: 'Apply an exact Robin replacement using the ETag returned by preview.',
    inputSchema: z.object({ dataverseUrl, flowId, oldText, newText, expectedEtag: z.string().min(1) })
  }, result(({ dataverseUrl, flowId, oldText, newText, expectedEtag }) => service.apply(dataverseUrl, flowId, oldText, newText, expectedEtag)));
  server.registerTool('pad_restore_change', {
    description: 'Restore a change made by this running MCP process if the flow has not changed.',
    inputSchema: z.object({ changeId: z.string().uuid() })
  }, result(({ changeId }) => service.restore(changeId)));
  return server;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  void serveStdio(() => createServer());
}
