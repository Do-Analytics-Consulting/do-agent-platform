# Changelog

## [Unreleased]

## [0.2.1] - 2026-09-11

- Adicionado planejamento por intenção ao runtime Do Agent para projetos novos ou vazios, com capacidades candidatas, maturidade e lacunas governadas antes da criação de `.ai/`.
- Corrigida a materialização automática das capabilities ativas do template e de suas dependências transitivas, incluindo `do-spec-driven`.
- Promovidos Power BI, Microsoft Fabric, Databricks, Python e `do-spec-driven` para uso ativo, com descoberta, composição, agentes, ownership e avaliações coerentes.
- Adicionado o agente de aplicações Python e alinhados runtime, templates, documentação e scaffolding ao fluxo governado.
- Promovido o plugin `do-agent` de piloto experimental para componente ativo da plataforma.

## [0.2.0] - 2026-09-10

- Adicionado o piloto do plugin/runtime `do-agent`, com instalação via marketplace Git, bootstrap seguro, descoberta por evidências e composição confirmada de skills e agentes a partir de snapshots versionados do GitHub.
- Integrada a skill transversal `code-simplifier` como experimental, com revisão antes de alterações, preservação de contratos, manifesto, ownership e avaliações.
- Aprofundadas 15 skills Microsoft Fabric com referências técnicas e avaliações, promovidas para experimental.
- Aprofundadas as skills Python de arquitetura, qualidade, erros, logging, nomenclatura, empacotamento, desempenho, segurança, testes e tipagem, com procedimentos específicos, referências e avaliações revisadas.
- Promovidos `fabric-local` e `fabric-core` para ativos apos a publicacao dos kits no repositorio `mcp-kits`; documentados os mapeamentos e fluxos de autenticacao Microsoft Entra.
- Adicionados os templates corporativos oficiais de Word e PowerPoint da Do Analytics, com integridade SHA-256, prévia e integração às skills de marca, documentos e slides.
- Registrados os MCPs locais power-bi-local (ativado), power-bi-report-local e databricks-local no manifest de governança (`mcp/registry.yaml`, `catalog.yaml`, `mcp/servers/`).
- Adicionadas três skills de eficiência de tokens para busca seletiva, compressão de contexto e entrega concisa.
- Adicionado preflight obrigatório por cliente com confirmação explícita, matriz efetiva de capacidades e bloqueio de divergências.
- Adicionados os seis logos SVG oficiais da Do Analytics à skill `do-brand`, com regras de seleção, integridade e aplicação.

## [0.1.0] - 2026-07-30

- Base completa de agentes, skills, MCPs, políticas, templates, geradores e CI.
