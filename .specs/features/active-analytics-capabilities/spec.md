# Capabilities analíticas ativas

**Status:** Approved

## Objetivo

Tornar Power BI, Microsoft Fabric, Databricks, Python e `do-spec-driven` utilizáveis pelo fluxo governado do plugin, sem ativar tecnologias de cliente sem confirmação.

## Requisitos

- **CAP-01:** o bootstrap deve materializar agentes e skills de toda capability já configurada como `active` no template.
- **CAP-02:** `token-efficiency` deve entregar automaticamente o `delivery-orchestrator-agent` e todas as suas dependências, incluindo `do-spec-driven`.
- **CAP-03:** Power BI, Fabric, Databricks e Python devem ter agente, skills e perfil de descoberta registrados com status de plataforma `active`.
- **CAP-04:** capabilities tecnológicas devem permanecer inativas no template e só serem compostas após evidência ou intenção registrada e confirmação explícita.
- **CAP-05:** os agentes materializados em `.codex/agents/*.toml` devem usar somente chaves suportadas pelo formato de subagentes do Codex; o contrato operacional deve permanecer em `developer_instructions`.
- **CAP-06:** bootstrap e composição devem rejeitar componentes ausentes, indisponíveis ou conflitantes sem sobrescrever conteúdo local.
- **CAP-07:** a suíte deve provar bootstrap base e composição ponta a ponta dos quatro domínios.

## Fora do escopo

- Publicação, instalação em PROD ou uso de credenciais reais.
- Ativação automática de PBI, Fabric, Databricks ou Python em projetos de cliente.
- Commit ou push.

## Aceite

- Testes unitários e de integração locais passam.
- Validadores de manifests, ownership, links, segredos, Ruff e mypy passam.
- O harness de avaliações passa para todos os componentes.
- Um projeto recém-inicializado contém `do-spec-driven` e o orquestrador materializados.
- Cada capability tecnológica pode ser descoberta e composta isoladamente em um projeto temporário.
