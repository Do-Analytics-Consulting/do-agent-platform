# Correção de GUID Dataverse no MCP Desktop

- Escopo: schema compartilhado de flowId em leitura, prévia e gravação; changeId de restauração continua UUID gerado pelo servidor.
- Causa: uuid() exigia bits de versão/variante RFC; guid() aceita o formato hexadecimal com hífens do Dataverse.
- Regressão: handshake stdio e tools/list verificam GUID Dataverse, UUID convencional e rejeição de ID malformado nas três ferramentas. Testes de serviço usam mocks, sem acesso ao Dataverse.
- Validação operacional informada pelo solicitante: após reiniciar o Codex, pad_read_flow leu o fluxo alvo com sucesso. Não repetida nesta entrega; nenhum fluxo foi alterado ou executado.
- Distribuição: servidor privado executado diretamente do checkout; Zod 4.1.12 já fixado. Sem bundle, bump ou migração de dados. Instalações existentes precisam atualizar o checkout registrado e reiniciar o processo MCP; instrução incluída no README.
- Risco: a validação passa a aceitar GUIDs sem versão UUID RFC, conforme o contrato flowId; controles de URL, ETag e gravação permanecem iguais.
- Premissa: a leitura operacional relatada foi realizada no ambiente autorizado pelo solicitante; não se infere validação operacional de escrita.
- Rollback: reverter o commit e reiniciar o MCP; isso volta a rejeitar esses GUIDs. Nenhuma migração ou alteração de fluxo a desfazer.

## Verificações desta entrega

- npm ci na árvore isolada: instalação concluída com lockfile inalterado.
- npm test na árvore isolada: 9 testes aprovados, 0 falhas.
- Revisão independente somente leitura: sem achados bloqueantes; confirmado suporte guid() na versão fixada e preservação de changeId UUID.
- git diff --check: aprovado.

## Handoff de segurança

npm audit identificou aviso alto preexistente no Zod 4.1.12: GHSA-mrhx-c7xc-m3w5 (exaustão de memória em coleções restritas muito grandes; intervalo informado <4.6.6). Encaminhar ao mantenedor da plataforma e segurança para avaliar alcance e atualizar a dependência em mudança própria com testes de compatibilidade MCP. Este patch não adiciona coleções nem altera dependências. O aviso permanece aberto.
