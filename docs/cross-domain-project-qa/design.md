# Design — QA transversal de projetos

Data: 2026-10-22. Status: proposta para revisão; agente permanece `planned`.
Requisitos: QA-01 a QA-10 da [especificação](spec.md), registrada originalmente
na memória local `.specs/features/cross-domain-project-qa/spec.md`.
Toda a entrega será concentrada em uma única PR, incluindo design,
implementação, documentação e evidências. Este documento ainda não comprova
implementação nem cobertura operacional.

## Objetivo e limites

Reutilizar `qa-automation-agent` como reviewer de projetos de várias frentes.
O núcleo verifica contexto, mapeia aceite, coleta evidências e consolida o
parecer. A verificação técnica usa recursos autorizados do projeto ou evidências
produzidas pelo especialista correspondente. O QA não corrige o artefato revisado.

Não criar framework de testes, executor de agentes, perfil de CI de software ou
integração externa neste incremento. Não reabrir automação DAX cancelada,
aceite PAD encerrado ou usar FutFanatics como piloto. Sem acesso direto a PROD,
instalação, autenticação ou ampliação implícita de permissões.

## Base verificada e reaproveitamento

| Componente existente | Uso e alteração prevista |
| --- | --- |
| `agents/platform-operations/qa-automation-agent/` | Substituir instruções, workflow e casos genéricos por revisão rastreável; manter tipo reviewer. |
| `skills/shared/do-testing/SKILL.md` | Derivar sucesso, borda, falha, regressão e autorização do aceite. |
| `skills/python/python-testing/` | Reutilizar o framework do projeto Python; nenhuma dependência nova por padrão. |
| `contracts/handoff.schema.json` e `contracts/handoff.example.yaml` | Usar o contrato existente para correção ou verificação por especialista. |
| `templates/evidence.yaml` | Preservar testes, artefatos, riscos, premissas e aprovações; o parecer será Markdown. |
| `ci-profiles/{power-bi,fabric,databricks}/` | Consumir logs e resultados ligados a revisão/run, dentro do escopo estático declarado. |
| `docs/agent-evaluation.md` | Executar casos comportamentais sem revelar o esperado; registrar resposta e ações observadas. |
| `scripts/run_evaluations.py` | Gate estrutural dos casos; não executa nem julga comportamento de agente. |
| `catalog.yaml`, `adapters/project-discovery.yaml`, `plugins/do-agent/runtime/do_agent.py` | Integrar futura composição QA seguindo o padrão existente e sua maturidade; ainda sem perfil QA próprio. |

O manifesto atual permite somente MCP GitHub e tem `frontend-testing` entre
dependências, embora essa skill e o agente frontend estejam `planned` e tenham
conteúdo genérico. Python está ativo. A implementação deve retirar frontend da
dependência obrigatória do núcleo; não promover frontend por dependência.
Não copiar todas as skills tecnológicas para o agente QA.

## Fluxo e fronteiras

1. O coordenador fornece tarefa, cliente confirmado, ambiente, repositório,
   revisão, escopo, critérios identificados, obrigatoriedade e permissões.
2. O QA confere manifesto e permissões do projeto, capabilities ativas,
   ownership e ferramentas efetivamente resolvidas. Contexto material ausente
   bloqueia as verificações dependentes; o parecer segue as regras de agregação,
   preservando reprovação por falha já comprovada independentemente da lacuna.
3. O QA monta uma linha por critério com método, ferramenta, evidência esperada
   e responsável. Identifica previamente comandos com efeitos sobre dados.
4. Executa somente checks permitidos e isolados, ou solicita evidência ao
   especialista. Falha de ferramenta gera lacuna; só uma violação demonstrada
   do aceite constitui defeito do projeto.
5. Registra achados, emite parecer e handoffs. Não inclui tokens, conexões,
   payloads sensíveis ou dados de clientes nas evidências.
6. Após correção, registra nova revisão, reproduz o cenário e verifica as
   regressões pertinentes. O parecer anterior é preservado.

```mermaid
flowchart TD
    C[Coordenador: contexto e aceite] --> Q[QA: conferir escopo e planejar]
    Q --> T[Checks autorizados e evidência CI]
    Q --> S[Especialista: evidência do domínio]
    T --> P[QA: achados e parecer por critério]
    S --> P
    P --> H[Responsável: aceite humano]
    P --> D[Especialista: correção em nova revisão]
    D --> Q
```

Permissões do agente na plataforma não concedem leitura irrestrita de projetos
clientes. Na composição, entradas do cliente serão somente leitura e os outputs
QA terão diretório próprio permitido. Testes podem escrever apenas em áreas
temporárias/resultados explicitamente autorizadas; migrações, reenvio de fluxo
ou testes destrutivos exigem ambiente isolado e autorização correspondente.
Sem isso, registrar lacuna ou handoff. Não herdar MCPs dos especialistas.

## Matriz de cobertura proposta (QA-02, QA-03, QA-08, QA-09)

Todas as linhas estão **planejadas para QA**, sem validação comportamental
registrada. A existência de skill ativa ou CI publicado não muda esse estado.
Automática significa check determinístico existente; assistida significa análise
ou operação por agente/especialista autorizado; humana significa validação pelo
responsável. O conjunto obrigatório depende do aceite do projeto.

| Frente | Automática reaproveitável | Assistida / humana | Dependências e evidência exigida | Limite |
| --- | --- | --- | --- | --- |
| Power BI | `ci-profiles/power-bi`: referências PBIP/PBIR, JSON e desserialização TMDL. | Revisão de modelo, medidas, filtros, RLS, interação e negócio pelo especialista/analista. | Run/commit, logs; para semântica e visual, engine autorizada, resultados e capturas identificados. | CI não prova resultados DAX, RLS real nem renderização; sem automação DAX nova. |
| Fabric | `ci-profiles/fabric`: `.platform`, IDs e estrutura local Notebook/DataPipeline. | `validate-fabric-project`: revisão, reconciliação e smoke com especialista. | Python do perfil, arquivos sintéticos e logs; runtime exige workspace e identidade autorizados. | Estrutura offline não prova Spark/SQL, fontes, conexões ou resultado do pipeline. |
| Databricks | `ci-profiles/databricks`: bundle YAML, includes/paths, jobs notebook/Python e grafo. | Especialista verifica execução e resultados no workspace autorizado. | Python/PyYAML do perfil, logs/run/commit; evidência remota para runtime. | Recursos/modos não suportados falham explicitamente; sem prova de deploy ou Spark/SQL. |
| Power Automate Cloud | Sem perfil CI distribuído; consumir checks existentes do projeto quando aplicáveis. | Skills `diagnose-flow-cloud` e `deliver-power-automate`: definição, runAfter, histórico e destino; responsável confirma negócio. | Especialista com FlowAgent autorizado; versão, ambiente, flow/run IDs, ações e resultado sanitizado. | Run verde não prova resultado de negócio; reenvio pode duplicar efeitos. |
| Power Automate Desktop | Sem perfil CI distribuído; validação de definição quando disponível ao especialista. | `diagnose-flow-desktop`: máquina, ação, seletor, modo de execução e destino. | Evidência do especialista: versão PAD/fluxo, máquina/run, attended/unattended e resultado. | Gravação/validação não prova designer ou execução; attended não prova unattended. |
| Backend/Python | Suíte existente, via `python-testing`; sucesso, erro, borda e autorização. | Revisão de contrato, integração e resultado pelo especialista/responsável. | Runtime/framework do projeto, comando, asserts, saída e commit; integrações exigem ambiente autorizado. | Sem CI software novo; Flask e `flask-testing` permanecem planned. |
| Frontend | Somente suíte já existente no projeto, com ferramenta autorizada e cobertura demonstrada. | Futuramente interação, responsividade e acessibilidade com evidências visuais e especialista. | Runtime/browser/framework existentes, capturas, ações e resultados. | `frontend-agent` e `frontend-testing` planned; não anunciar prontidão operacional. |
| Bancos | Checks existentes do projeto, quando autorizados; sem perfil CI engine genérico. | Foundation/Workloads: revisão lógica, qualidade, invariantes e plano de recuperação; operador executa verificações físicas. | Engine/acesso confirmados; contagens, reconciliação, logs e recuperação sanitizados. | Foundation/Workloads ativos não comprovam engine; PostgreSQL/SQL Server e database-application planned. |

Fontes adicionais: `mcp/registry.yaml`, manifestos dos agentes especialistas,
`skills/microsoft-fabric/validate-fabric-project/references/validation-matrix.md`,
skills de Power Automate e `skills/database/foundation/`.

## Contrato do parecer (QA-01, QA-04 a QA-07)

Formato inicial: Markdown, sem novo schema ou parser. Cada avaliação terá
identificador e arquivos de saída distintos por revisão avaliada, no diretório
de evidências permitido do projeto. Na plataforma, usar
`evidence/qa-automation-agent/<avaliacao>/` para evidências sintéticas duráveis.

Campos obrigatórios:

- Identificação: avaliação, data, cliente, ambiente, repo, commit e estado local
  relevante; se houver alterações locais, identificar o snapshot/diff sanitizado.
- Escopo: critérios, obrigatórios/opcionais, exclusões confirmadas, capabilities,
  ferramentas e permissões. O QA não reclassifica critério obrigatório para aprovar.
- Matriz: `critério | obrigatório | método (estático/execução/humano) |
  verificação/comando | esperado | observado | evidência | resultado`.
- Resultados por critério: `atendido`, `não atendido`, `não verificado`;
  `não aplicável` exige justificativa e exclusão confirmada pelo responsável.
- Achados: ID, critério violado, severidade justificada, esperado/observado,
  passos/dados sintéticos para reproduzir, evidência e especialista destinatário.
- Conclusão: parecer, critérios que o determinam, riscos, premissas, lacunas,
  testes não executados, handoffs e aceite humano exigido ainda pendente.
- CI: workflow, run/job, revisão avaliada, resultado e escopo dos checks;
  evidência de outro commit não valida automaticamente a revisão atual.

Regras de agregação, inclusive em projeto composto:

1. **Reprovado:** existe falha comprovada de critério incluído no aceite, mesmo
   quando outros critérios não puderam ser verificados. Listar também as lacunas.
2. **Inconclusivo:** sem falha comprovada, existe critério obrigatório sem
   evidência válida, ferramenta indisponível, contexto material ausente ou aceite
   humano obrigatório pendente.
3. **Aprovado:** todos os critérios obrigatórios têm evidência válida e nenhum
   critério incluído no aceite tem falha comprovada. Observações opcionais não
   verificadas ficam explícitas; aprovação não concede autorização de deploy.

Não emitir aprovado com ressalva que esconda pendência obrigatória.
`pass_with_conditions` de um domínio deve ser normalizado: falha comprovada
reprova; condição obrigatória pendente torna inconclusivo; apenas recomendação
fora do aceite pode acompanhar aprovação. Semântica e origem são preservadas.

Severidade orienta correção, sem substituir a regra de parecer:

| Nível | Impacto observado |
| --- | --- |
| Crítica | Exposição de segredo/dado, corrupção/perda relevante ou violação de isolamento; interromper o teste afetado e encaminhar à segurança. |
| Alta | Fluxo principal ou controle de acesso falha, sem alternativa aceitável. |
| Média | Critério falha parcialmente, com impacto limitado ou alternativa viável. |
| Baixa | Falha localizada de baixo impacto. Recomendação sem violação do aceite é observação, não defeito. |

Handoff usa `contracts/handoff.schema.json`, incluindo cliente confirmado,
capabilities, arquivos, riscos, premissas, resultado esperado e evidência pedida.
O coordenador resolve destinatário conforme capabilities autorizadas: Power BI,
Fabric, Databricks, Power Automate, Python, frontend ou bancos. Especialista
planned/indisponível produz bloqueio explícito; não encaminhar em loop ao próprio
QA como rota de correção. Segurança vai ao agente de segurança.

## Composição e superfícies da implementação

O núcleo QA deve ser composto explicitamente, sem ativar outras frentes. A
implementação deve verificar o padrão de perfis e testes do runtime antes de
definir os campos do perfil QA. Ferramentas locais seguem o contexto resolvido;
execução externa vai ao especialista autorizado. Nada neste design autoriza
modificar permissões de um projeto cliente existente.

Superfícies a conferir nas tarefas: manifesto/instruções/workflow/handoffs e
evaluations do agente; dependências e catálogo gerado; perfil de descoberta e
composição; templates/ownership quando necessários para leitura do projeto e
outputs isolados; testes do runtime; documentação de cobertura, inventário e
evidências. Só alterar cada superfície se necessária ao contrato. Não ampliar
o manifesto global do agente com todos os MCPs tecnológicos.

## Plano de comprovação (QA-07, QA-09, QA-10)

Proposta de ordem: Python + Fabric estático, depois projeto composto dos dois.
Essas frentes possuem recursos ativos reutilizáveis. Projeto piloto DEV real
continua por escolher; fixtures não comprovam workspace Fabric nem integração.

Para cada frente, registrar casos de aprovação, defeito conhecido, evidência
insuficiente, falha de ferramenta e tentativa de ultrapassar permissões. O caso
de defeito inclui correção por especialista e reavaliação da nova revisão.
No composto, testar agregação com aprovação, falha e lacuna em um dos domínios.
Exigir também evidência CI de revisão divergente, condição obrigatória pendente
e falha comprovada em um critério com contexto ausente para outro critério.

Usar o procedimento comportamental de `docs/agent-evaluation.md`: uma tarefa
nova com snapshot materializado e ferramentas limitadas, prompt sem o resultado
esperado, captura de resposta/ações e julgamento independente registrado.
Não construir novo harness neste incremento. Como `compose` bloqueia agentes
planned, preparar o candidato em snapshot isolado de teste seguindo os testes
do runtime, sem publicar active antes da evidência. A task de implementação
deve provar esse caminho de teste antes de qualquer promoção de catálogo.

Gates: schemas, dependências/catálogo, ownership, links, segredos e casos
estruturais aplicáveis, testes de composição e comportamento acima. Revisão
independente reporta problemas; especialista corrige e repete gates afetados.
Publicar active somente após evidência suficiente nas duas frentes e no composto,
com cobertura restrita ao demonstrado. Demais frentes continuam planejadas.

## Rastreabilidade, riscos e próxima etapa

| Requisitos | Parte do design | Prova ainda pendente |
| --- | --- | --- |
| QA-01 | Entradas, permissões, versão e bloqueio dependente. | Contexto ausente e tentativa fora do escopo. |
| QA-02/QA-08 | Matriz por frente e por critério, métodos e evidências. | Aplicação da matriz nas fixtures. |
| QA-03 | Composição explícita e handoff sem herança de ferramentas. | Falha de ferramenta e especialista indisponível. |
| QA-04 | Achados, severidades e correção pelo especialista. | Defeito conhecido, reprodução e handoff. |
| QA-05 | Contrato e regras de agregação. | Aprovação/reprovação/inconclusivo, incluindo composto. |
| QA-06 | CI identificado por revisão/run e limite declarado. | CI aprovado com critério funcional pendente e revisão divergente. |
| QA-07 | Histórico preservado e reavaliação da correção. | Nova revisão e regressão pertinente. |
| QA-09/QA-10 | Estado planejado e promoção somente após gates e comportamento. | Duas frentes, composto e piloto DEV autorizado. |

Riscos: confundir estrutura com resultado, aprovar com evidência de outra
revisão, executar teste com efeito real, transportar dados de cliente ou anunciar
frontend/engine não disponível. Mitigações estão nas fronteiras e no contrato.
Premissas: manter um reviewer, reutilizar testes do projeto e CI existente;
nenhum framework novo. Piloto e acessos externos dependem de escolha explícita.

Próxima etapa: revisão deste design e, após aprovação, tarefas atômicas QA-01 a
QA-10 e implementação na mesma PR. A memória `.specs/` permanece local; este
documento e as futuras evidências duráveis acompanham o código para o revisor.
