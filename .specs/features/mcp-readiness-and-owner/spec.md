# Prontidão de MCPs e owner obrigatório

**Status:** Proposed

## Objetivo

Permitir que o runtime informe, para qualquer MCP resolvido, como ele pode ser usado no projeto: se já está configurado no host, se um alias compatível existe, se exige configuração, autenticação ou um kit governado. Tornar também o `owner` um dado obrigatório e verificável de todo projeto governado.

## Requisitos

- **MCP-01:** o catálogo deve manter metadados estruturados de prontidão para cada MCP `active`: transporte, aliases de clientes MCP, documentação governada, modalidade de preparação e pré-requisitos sem valores sensíveis.
- **MCP-02:** `resolve` deve preservar o campo compatível `mcp_servers` e acrescentar os detalhes de prontidão de cada MCP retornado.
- **MCP-03:** o runtime deve verificar, sem expor segredos, a configuração MCP global e a específica do projeto e classificar cada MCP como `ready`, `configured-unverified`, `needs-install`, `needs-configuration`, `needs-auth` ou `not-applicable`.
- **MCP-04:** aliases declarados no catálogo devem ser reconhecidos. Um nome parecido, mas não declarado, não deve ser tratado como compatível.
- **MCP-05:** MCPs locais ausentes devem apontar para o kit/procedimento governado; MCPs remotos devem apontar para endpoint, autenticação e documentação governados. O runtime não instala software, não inicia OAuth e não grava credenciais automaticamente.
- **MCP-06:** o contexto persistido em `.ai/resolved-context.yaml` deve conter o estado e a orientação de cada MCP, sem tokens, valores de variáveis ou perfis autenticados.
- **MCP-07:** o contrato gerado para agentes deve instruí-los a consultar a orientação resolvida antes de alegar ausência de MCP, solicitar instalação ou solicitar autenticação.
- **OWN-01:** `init` e `adopt` devem exigir um `owner` explícito e gravá-lo em `.ai/project.yaml`.
- **OWN-02:** `owner` vazio, ausente ou com placeholder como `replace-me` deve bloquear bootstrap e `validate`.
- **OWN-03:** projetos legados com owner inválido devem receber erro claro e nenhuma correção automática por inferência.

## Fora do escopo

- Instalar MCPs, pacotes, executáveis ou ferramentas externas sem aprovação humana explícita.
- Autenticar OAuth, listar perfis privados ou persistir credenciais.
- Testar conectividade de serviços remotos como parte da validação estrutural.
- Alterar automaticamente configurações globais do Codex ou projetos cliente existentes.

## Aceite

- `databricks-local` resolvido inclui o kit `databricks-mcp`, configuração por projeto, variáveis requeridas apenas pelos nomes e estado local seguro.
- `fabric-core` resolvido é identificado como remoto/OAuth, sem ser apresentado como instalação de kit local.
- `power-bi-local` reconhece somente aliases explicitamente registrados, como `powerbi-modeling-mcp` quando declarado no catálogo.
- O contexto não contém tokens, URLs privadas, valores de variáveis nem nomes de perfis autenticados.
- Um bootstrap com owner válido passa; `replace-me` e owner ausente falham em bootstrap e validação.
- Suíte do runtime, validações da plataforma e verificações de segredos passam.

## Premissas e riscos

- A inspeção de configuração local é uma evidência de disponibilidade, não prova de conectividade ou de autorização no serviço remoto.
- A detecção precisa tolerar clientes Codex indisponíveis ou configuração não legível, retornando `configured-unverified` em vez de inventar estado.
- Metadados de aliases e instalação precisam ser versionados no catálogo para evitar heurísticas de nome inseguras.
