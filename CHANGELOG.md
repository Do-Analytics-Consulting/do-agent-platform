# Changelog

## [Unreleased]

- Promovida a frente Flask generalista para `active` na PR #62, conforme autorização do responsável: 21 skills, agente specialist com handoffs, validação de dependências transitivas no runtime (plugin `0.3.0+codex.20261105000100`) e fixture sintética com API/Jinja, identidade, CSRF, persistência com Alembic, arquivos, HTTP de saída e background simulados, saúde, correlação e logs. Validados 48 testes da fixture, ensaio Docker local em loopback com persistência após recriação e 13 casos comportamentais isolados (C11 aprovado após reteste). Checks serão repetidos no commit de promoção; aceitação e merge da PR pendentes.

- Corrigida a validação de IDs do MCP Power Automate Desktop para aceitar GUIDs Dataverse sem versão UUID RFC, mantendo rejeição de IDs malformados e cobertura de leitura, prévia e gravação.

- Preservados dez casos documentais sintéticos de Power Automate Cloud/Desktop, com defeito, reteste e lacunas operacionais explícitas.
- Acrescentadas fixtures e evidências de avaliação QA estática para Power BI/PBIP e Databricks, incluindo defeito, correção, lacunas, ferramenta ausente e recusa de instrução hostil; validação operacional continua pendente.
- Implementado o reviewer QA transversal e a skill `do-project-qa`, com composição explícita `project-qa`, parecer rastreável, handoff sem autocorreção e fixtures Python/Fabric estático; planejamento preservado na spec local, cobertura e evidências documentadas separadamente.
- Orientados bootstrap, skills e guias para planejar/aplicar documentação oficial após composição, preservar documentos e proveniência e preencher lacunas somente com evidências; plugin atualizado para `0.3.0+codex.20261021000100` para distinguir esta distribuição na atualização.
- Distribuídos sete modelos Markdown oficiais de documentação de projetos do guia Do-Analytics, com commit fixado, hashes SHA-256 e seleção comum/Power BI; a autoria permanece no repositório oficial.
- Adicionada descoberta das CLIs `pbi-cli` e Power BI Desktop Bridge no contexto do Do Agent, com versões fixadas e instalação governada pelos registros oficiais. Adaptadas as 13 skills temáticas do pbi-cli para Codex, compostas por capability em `.agents/skills` sem modificar Claude Code.
- Alinhados o guia de instalação e a skill de bootstrap ao `--owner` obrigatório; esclarecido que o bootstrap preserva `AGENTS.md` existente, registra intenção somente quando informada e que citar um agente materializado não inicia um subagente.
- Adicionada regressão para falha do instalador MCP de projeto: o runtime remove o kit copiado e não registra instalação quando o comando falha. O status agora distingue Code Health da qualidade das instruções e dos gates de distribuição.
- Corrigida a validação de ownership para conferir origem e destino de renames; o bootstrap agora desfaz arquivos materializados quando uma etapa tardia falha, com regressões para os dois casos.
- O verificador de links agora examina Markdown rastreado pelo Git, sem confundir clones e ferramentas locais ignorados com documentação da plataforma.
- Aprofundadas 11 skills transversais ativas e seus casos de avaliação situacional; o gate informa explicitamente que valida definições, não comportamento. Adicionado protocolo de avaliação manual.
- Alinhados o guia de uso e o status às entregas Fabric/Databricks e ao estado `planned` dos agentes de QA e segurança.
- Adicionado guia prático de desenvolvimento com agentes Do Agent, incluindo bootstrap, preflight, `do-spec-driven`, papéis, PR, CI e handoff local; README e instalação agora apontam para o fluxo.
- Adicionado perfil CI Databricks offline para bundles YAML com jobs e tarefas notebook/Python locais: includes e arquivos, chaves e dependências de tarefas, testes e scan de segredos. Cobertura limitada e explícita, sem autenticação, execução ou deploy; materialização preserva permissões e arquivos existentes.

- Adicionado perfil CI Fabric offline para `.platform` v2, Notebook e DataPipeline, com testes distribuídos, materialização governada e workflow sem credenciais Fabric; tipos sem cobertura falham explicitamente.

- Registrado aceite do responsável encerrando a frente PAD; validações adicionais deixam de ser gates e o próximo planejamento de CI é o perfil de software.
- Consolidado o status da plataforma após as PRs #48–#51, com inventário atual, permissões gerais local/dev, limites da conferência PAD e pendências de migração e UAT.
- Projetos novos ou adotados sem `.ai/` passam a permitir leitura e escrita do projeto em local/dev e a usar o perfil MCP `development`; segredos e produção permanecem bloqueados.
- Documentada a descoberta autônoma da URL da Web API do Dataverse para o MCP Desktop e a interpretação de `provisioned: false` do FlowAgent, com caso de avaliação.
- Removida a restrição do MCP Desktop por tipo de ambiente Dataverse; gravações dependem das permissões Azure CLI, mantendo validação de fluxo PAD, ETag e releitura.
- Adicionado planejamento e materialização explícita de CI por projeto no Do Agent, começando por perfil Power BI PBIP/TMDL derivado de piloto validado; arquivos existentes e permissões do cliente são preservados.
- Validada a materialização do perfil Power BI em segundo repositório sintético de DEV, com os jobs `pbip` e `secrets` aprovados na Action da PR.
- Alinhados README e inventário de skills ao status publicado da capability Power Automate; documentada a instalação do MCP Desktop em cada máquina.
- Distribuído o MCP local de autoria Power Automate Desktop com configuração dinâmica por fluxo, escrita restrita a sandbox/developer e skills Desktop separadas para UI e conectores; adicionados catálogos de descoberta com atribuição.
- Ativada a capability Power Automate no Do Agent: agente, seis skills e FlowAgent governados, com descoberta Cloud/PAD, composição confirmada em snapshot, roteiros de autoria, diagnóstico e entrega, avaliações e separação entre validação estrutural e execução real.
- Substituída a Action licenciada de Gitleaks pelo CLI em contêiner para examinar os commits de PR sem licença da organização.
- Corrigida a tipagem do runtime de MCPs para restaurar o gate `mypy` do workflow `validate`.
- Refinado o roteamento do agente Fabric por tarefa, com exemplos verificáveis de arquitetura, replay Lakehouse, CI/CD e validação; adicionados casos situacionais e piloto temporário de composição, preservando as skills já oferecidas pelo plugin.
- Aprofundadas e ativadas as quatro skills Database Workloads com casos situacionais; adicionados agente e capability separados da Foundation, sujeitos a confirmação explícita e sem ativar engines ou MCPs. A intenção genérica `lakehouse` propõe Workloads; Fabric continua exigindo menção explícita.
- Ampliados os sinais de intenção de Database Foundation para reconhecer modelagem de pedidos e evolução de schema no planejamento de projetos novos; validado em piloto DEV sintético.
- Promovidos Database Foundation e seu agente para uso ativo, com 16 skills compostas por confirmação explícita; aprofundadas as decisões de integridade, identidade e desempenho, suas avaliações e a matriz de prontidão. Workloads, PostgreSQL e SQL Server seguem planejados.
- Aprofundadas as skills Database Foundation de evolução de schema, segurança de migração e estratégia de chaves com casos resolvidos, critérios de avanço/parada, referências primárias e avaliações situacionais; naquele corte, os status ainda eram planejados.
- Ajustada a leitura de configurações MCP no runtime do Do Agent, preservando apenas nomes de variáveis e campos seguros dos requisitos de máquina.
- Reforçada a governança de contribuição com validação do formato da branch,
  correspondência do ator e atualização obrigatória do changelog em PRs.
- Aprofundadas as 16 skills de Database Foundation com decisões portáveis,
  evidências, limites de dialeto, avaliações e orientação para migrations
  reversíveis; naquele corte, Database, o agente e MCPs ainda eram planejados.
- Removidas as duplicatas planejadas de Database para Fabric Warehouse e
  Databricks, que já possuem capabilities especializadas próprias.

## [0.3.0] - 2026-09-14

- Incorporadas as 31 skills estáveis de `databricks/databricks-agent-skills`, com commit fixado, licença, NOTICE, catálogo e dependências do agente Databricks.
- Incorporadas 22 skills oficiais adicionais de Microsoft Fabric e o conjunto oficial Power BI para modelo semântico e relatório.
- Adicionado o agente Power BI Report, com a capability `power-bi-report` e o MCP `power-bi-report-local` para PBIP/PBIR, páginas, visuais, temas e validação; o agente semântico mantém sua fronteira em TMDL/DAX/modelo.
- Aprofundadas as skills e o fluxo do agente Python com referências Python, PyPA, pytest e Ruff, seleção por risco e evidência de build/teste/tipagem quando aplicáveis.
- Adicionada verificação de proveniência e licença às coleções vendorizadas e liberados os projetos para compor somente capabilities efetivamente selecionadas.

## [0.2.2] - 2026-09-11

- Projetos inicializados pelo Do Agent agora contêm apenas as capabilities-base e as tecnologias efetivamente compostas; tecnologias não selecionadas deixam de aparecer como `planned`.
- A resolução bloqueia tarefas que correspondem a lacunas conhecidas da plataforma, impedindo que o agente semântico Power BI trate visuais, páginas, dashboards, PBIR ou temas como cobertura disponível.
- Corrigido o registro da versão do snapshot em `.ai/agent-platform.yaml` e `.ai/project-intent.yaml`; alinhada a documentação para usar o preflight do runtime, não um script inexistente no projeto cliente.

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
