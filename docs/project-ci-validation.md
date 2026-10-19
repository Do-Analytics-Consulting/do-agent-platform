# CI por projeto

O Do Agent materializa um perfil de CI versionado no repositório do projeto por ação explícita. O perfil `power-bi` cobre a estrutura de um projeto PBIP, o parsing dos arquivos TMDL e uma varredura de segredos. Os arquivos gerados ficam no projeto e passam pela PR normal; `compose` não instala CI.

## Fluxo

1. O responsável confirma cliente, ambiente e perfil. O comando `ci` consulta o snapshot versionado da plataforma e apresenta os destinos propostos sem escrever arquivos.
2. O projeto deve permitir leitura e escrita nesses destinos em `.ai/permissions.yaml`. O template padrão permite edição do projeto em local/dev; `never_access`, `never_modify` e as permissões específicas do cliente prevalecem.
3. `--approve-profile power-bi --expected-commit <snapshot_commit>` aplica apenas o perfil planejado no mesmo commit. Arquivos idênticos são preservados. Se algum destino existir com conteúdo divergente, a operação para sem substituir arquivos; o conflito é resolvido pelo responsável.
4. A PR do projeto dispara o workflow local. O Codex pode consultar a execução durante a sessão de desenvolvimento e investigar logs; o runner não chama modelos.

O perfil é distribuído pelo commit do snapshot da plataforma. Projetos que já receberam arquivos não são atualizados silenciosamente: uma versão nova é revisada como mudança própria.

## Cobertura do perfil Power BI

A ampliação para validação técnica de expressões DAX está em prova de ferramenta.
O [relatório de prontidão](power-bi-dax-validation.md) registra a limitação observada do
MCP offline e a dependência de escolher um validador apropriado. Essa investigação não
acrescenta um gate DAX ao perfil distribuído.

- Estrutura PBIP: referências de relatório/modelo, JSON, TMDL presente e consistência das páginas. Uma página pode ser removida se `pageOrder`, arquivos e páginas ativa/inicial continuarem coerentes.
- TMDL: app .NET 8 chama `TmdlSerializer.DeserializeDatabaseFromFolder` do pacote `Microsoft.AnalysisServices` 19.118.3.0. A [documentação Microsoft](https://learn.microsoft.com/en-us/analysis-services/tmdl/tmdl-how-to?view=sql-analysis-services-2025) descreve os erros de sintaxe e metadados que a desserialização detecta.
- Segredos: Gitleaks CLI no workflow, sem `gitleaks-action`.

Esses checks não executam DAX, não consultam fontes, não validam regras de negócio e não publicam Power BI. Falta de ferramenta, parser ou configuração é falha de CI, não sucesso.

## Evidência de origem

O perfil foi reescrito a partir do [piloto PBIP](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/tree/ba7744585f5fed56c069a3c5e5008a988d4bb7c6). A [PR #2](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/pull/2) foi integrada; [os três jobs passaram no PR](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/actions/runs/38607311338) e [após o merge](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/actions/runs/38610476457). A execução do PR incluiu uma mutação de TMDL inválido e confirmou falha do parser. Isso prova os checks no piloto; a materialização em outro projeto exige validação separada.

O pacote Microsoft é referenciado via NuGet e não é redistribuído pela plataforma. Seu [registro oficial](https://api.nuget.org/v3/catalog0/data/2026.10.09.07.16.15/microsoft.analysisservices.19.118.3.json) aponta para termos de licença Microsoft. Dependências externas do workflow devem ter referências imutáveis conforme a [orientação de segurança do GitHub](https://docs.github.com/en/actions/reference/security/secure-use).

## UAT da materialização em outro repositório

Em 2026-10-16, o comando `ci` do snapshot `c26c869727fa8414960391210d91dfd630d35e5a` aplicou o perfil `power-bi` ao [projeto temporário sintético de DEV](https://github.com/Do-Analytics-Consulting/do-agent-ci-power-bi-uat-20261016). O plano identificou o PBIP, não encontrou bloqueios nem conflitos e criou os cinco arquivos declarados pelo perfil. Uma nova consulta preservou os cinco arquivos sem alterações. O validador estrutural e os testes Python passaram localmente; no Windows, um dos cinco testes foi ignorado porque a criação de symlink não estava disponível.

A [PR #1 do projeto temporário](https://github.com/Do-Analytics-Consulting/do-agent-ci-power-bi-uat-20261016/pull/1) contém apenas os arquivos materializados. A [execução da Action no PR](https://github.com/Do-Analytics-Consulting/do-agent-ci-power-bi-uat-20261016/actions/runs/38900286701) passou nos jobs `pbip` e `secrets`. O job `pbip` executou testes, validação estrutural e desserialização TMDL com o pacote Microsoft. Isso comprova a materialização e a execução remota em outro repositório, separadamente do piloto de origem.

O PBIP de UAT contém um modelo sintético sem tabelas: essa execução não verifica regras de negócio, DAX, conexão a fontes nem referências de campos em visuais. O GitHub registrou avisos sobre a migração das Actions fixadas de Node.js 20 para 24 e a futura mudança da imagem `ubuntu-latest`; acompanhar essas dependências ao atualizar o perfil.

## Cobertura do perfil Fabric

O perfil `fabric` distribui `.github/workflows/validate-fabric.yml`, `scripts/validate_fabric.py` e `tests/test_validate_fabric.py`. Use o mesmo fluxo acima com `--profile fabric` e `--approve-profile fabric`. O planejamento exige ao menos um arquivo `.platform` no inventário do projeto; esse sinal não ativa capabilities e não declara que o conteúdo já é válido. A Action valida o projeto inteiro, sem credenciais Fabric ou dependências Python externas.

- `.platform`: JSON objeto, `metadata.type` e `metadata.displayName` não vazios, `config.version: "2.0"` e `config.logicalId` UUID único no root. IDs são preservados, inclusive em pastas com nomes diferentes do displayName. O perfil aplica um subconjunto estático explícito do [schema Microsoft v2](https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json); não exige todos os campos do schema (por exemplo, `$schema`), não baixa schemas nem usa URLs fornecidas pelo projeto como autoridade.
- `Notebook`: exatamente um `notebook-content.py`, `.sql`, `.scala`, `.r` ou `.ipynb`. Texto precisa ser UTF-8 não vazio; ipynb precisa ser objeto JSON com `cells` array. Magics são aceitas; nenhum conteúdo é executado ou tratado como Python puro. Os formatos de texto seguem o Git Fabric. `.ipynb` é uma checagem estrutural adicional de export (somente objeto e cells), não uma afirmação de formato Git oficial ou validação completa de notebook.
- `DataPipeline`: `pipeline-content.json` objeto com `properties` objeto. `activities` pode estar ausente ou ser array vazio; cada atividade presente exige `name`, `type` e `typeProperties` objeto. Tipos de atividade não são limitados a uma enumeração local.
- Nenhum item, metadados inválidos, logicalIds duplicados, links/junctions, conteúdo ausente/inválido e outros tipos de item falham com diagnóstico. `item.metadata.json`/`item.config.json` são formato legado sem cobertura e falham explicitamente. Não há sucesso parcial silencioso: um Lakehouse ou Warehouse exige ampliação futura do perfil antes de ficar verde.
- Workflow executa os testes distribuídos, validador offline e Gitleaks CLI com referências imutáveis herdadas do perfil Power BI. `contents: read` é a única permissão declarada.

Fontes dos contratos: [formato de código no Git](https://learn.microsoft.com/en-us/fabric/cicd/git-integration/source-code-format), [controle de versão de notebooks](https://learn.microsoft.com/en-us/fabric/data-engineering/notebook-source-control-deployment) e [definição DataPipeline](https://learn.microsoft.com/en-us/rest/api/fabric/articles/item-management/definitions/datapipeline-definition). O exemplo antigo de `.platform` na página de formato Git difere do schema v2; este perfil exige `config.version` conforme o schema atual.

Esses checks não validam sintaxe Spark/SQL, execução, dados, permissões de workspace, bindings remotos, configuração entre ambientes, deploy ou rollback. GUIDs de conexões não são classificados como segredos por heurística. Validade estrutural não prova comportamento no Fabric.

Os testes locais incluem contratos positivos/negativos e materialização em projeto temporário separado, com idempotência, conflitos, permissões e bloqueio PROD. A UAT remota em repositório DEV sintético está registrada abaixo; não há execução em workspace Fabric nesta etapa.

Os dois templates tiveram o comando Gitleaks corrigido para manter dir --redact . antes do comentário shell da versão. Projetos já materializados precisam revisar essa atualização; o runtime não sobrescreve seus arquivos.

## UAT Fabric em repositório separado

Em 2026-10-16, o cliente `do-analytics-ci-fabric-pilot`, ambiente DEV, foi adotado com o snapshot main `0b883c3`. O runtime remoto do snapshot `e8d0dc9dbc94e8969eaed4713a6d42056e880977` materializou o perfil `fabric` no [repositório privado sintético](https://github.com/Do-Analytics-Consulting/do-agent-ci-fabric-uat-20261016). A [PR #1](https://github.com/Do-Analytics-Consulting/do-agent-ci-fabric-uat-20261016/pull/1) contém os três arquivos distribuídos. Uma reconsulta preservou os três arquivos e seus hashes, sem conflitos ou bloqueios de permissão.

A [execução positiva](https://github.com/Do-Analytics-Consulting/do-agent-ci-fabric-uat-20261016/actions/runs/38953616589), commit `af2bbbf`, aprovou os jobs `fabric` e `secrets`: sete testes distribuídos passaram e o scanner examinou aproximadamente 169 KB. O piloto contém um Notebook e um DataPipeline sintéticos; nenhuma conexão, dado de cliente ou workspace Fabric foi utilizado. Isso comprova materialização e execução da Action em outro repositório, sem provar execução no serviço Fabric.

A mutação negativa removeu o `logicalId` do Notebook no commit `cc48e98`. A [execução negativa](https://github.com/Do-Analytics-Consulting/do-agent-ci-fabric-uat-20261016/actions/runs/38953923750) falhou no job `fabric`, com `logicalId must be a UUID string` e exit code 1; `secrets` passou. O commit `bfdb85138b2de57a751f115401105722559ea44d` reverteu a mutação; a [execução de recuperação](https://github.com/Do-Analytics-Consulting/do-agent-ci-fabric-uat-20261016/actions/runs/38954024535) voltou a aprovar os jobs `fabric` e `secrets`. Os três cenários demonstram passagem inicial, bloqueio da alteração inválida e recuperação após restaurar o contrato. Na plataforma, os checks da [PR #54](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/54) passaram, incluindo 92 testes pytest no Linux, Ruff, mypy e gates de catálogo, avaliações, links e segredos.
## Cobertura do perfil Databricks

Use `--profile databricks` e `--approve-profile databricks` no mesmo fluxo de plano/aplicação. O projeto precisa ter `databricks.yml` na raiz; esse sinal não ativa capabilities nem comprova que o bundle é válido. São distribuídos workflow, validador e testes, sem CLI ou credenciais Databricks. PyYAML 6.0.3 é instalado pela Action, que não usa construtores YAML inseguros.

- Configuração: documentos YAML objeto e chaves únicas, `bundle.name` não vazio, `include` como lista de padrões locais com arquivos existentes. Includes são resolvidos a partir da raiz do bundle; referências de tarefas partem do YAML que as declara. Includes encadeados e globs são inspecionados sem atravessar links/junctions nem sair do projeto.
- Recursos: somente `resources.jobs`, com lista não vazia de tarefas `notebook_task` ou `spark_python_task`. Confere existência de `notebook_path`/`python_file` locais. Conteúdo de notebooks/scripts não é executado nem analisado como Python puro, portanto magics não são erro de sintaxe deste check.
- Grafo: `task_key` não vazio e único por job, `depends_on` apontando para tarefas existentes e ausência de ciclos. Targets sem overrides de recursos são aceitos.
- Fora da cobertura: overrides `targets.*.resources`, o mesmo job repartido em vários YAMLs, outros tipos de recurso/tarefa, caminhos de workspace/GIT/URI, arquivos fora da raiz e substituições em caminhos falham explicitamente. Recursos gerados em Python e schema completo não são avaliados. Um projeto Databricks válido pode precisar de outro perfil se usar esses recursos.
- Testes: a Action executa os testes distribuídos e descobre unittest do projeto em `tests/test_*.py`. Dependências e outro runner (por exemplo pytest ou Spark) exigem adaptação revisada no projeto; o perfil não instala dependências arbitrárias nem afirma ter executado testes que não descobre. Como em qualquer CI que roda testes do projeto, estes são código executável: o workflow usa `pull_request`, leitura mínima e nenhum segredo Databricks.
- Segredos: Gitleaks CLI com imagem fixada por digest, `dir --redact .`, igual aos outros perfis.

O resultado é um subconjunto estático, não validação completa do schema do bundle, nem prova de deploy. Não resolve variáveis/lookup, não consulta identidade, workspace, clusters, dados ou permissões, não executa jobs/pipelines, Spark/SQL, build, deploy ou rollback. A validação oficial `databricks bundle validate` tem contexto de autenticação próprio e fica separada deste incremento.

Contratos de referência: [configuração](https://docs.databricks.com/aws/en/dev-tools/bundles/settings), [tarefas de jobs](https://docs.databricks.com/gcp/en/dev-tools/bundles/job-task-types), [overrides por target](https://docs.databricks.com/aws/en/dev-tools/bundles/overrides) e [comando oficial de validação](https://docs.databricks.com/aws/en/dev-tools/cli/bundle-commands).

## UAT Databricks em repositório separado

Em 2026-10-19, o responsável confirmou o cliente `do-analytics-ci-databricks-pilot` (Do Analytics Databricks CI Pilot), ambiente DEV e [piloto privado sintético](https://github.com/Do-Analytics-Consulting/do-agent-ci-databricks-uat-20261019). A adoção usou `main` em `75f4162`; governança e CI foram enviados pela [PR #1](https://github.com/Do-Analytics-Consulting/do-agent-ci-databricks-uat-20261019/pull/1). O runtime atualizado da plataforma planejou/aplicou o perfil a partir do snapshot remoto `6582e3e04b198eee52fe4b4f326ffc813b4af176`. O plano confirmou `databricks.yml` como evidência, criou três arquivos e a repetição preservou os três hashes, sem conflitos ou bloqueios.

O [cenário positivo](https://github.com/Do-Analytics-Consulting/do-agent-ci-databricks-uat-20261019/actions/runs/39264855628), commit `5814037`, passou nos jobs `databricks` e `secrets`: 12 testes distribuídos, validação estática e 13 unittest na descoberta geral (os 12 distribuídos e um teste puro do projeto). O scanner examinou aproximadamente 176 KB sem achados. O bundle sintético tem YAML separado de job, um notebook e um script Python com dependência entre tarefas; nenhum notebook/job foi executado.

A [mutação negativa](https://github.com/Do-Analytics-Consulting/do-agent-ci-databricks-uat-20261019/actions/runs/39265077866), commit `923ec15`, mudou `depends_on` para uma tarefa inexistente. O job `databricks` falhou na validação estática com `depends_on references unknown task_key` e exit code 1. A [restauração](https://github.com/Do-Analytics-Consulting/do-agent-ci-databricks-uat-20261019/actions/runs/39265267630), commit `1ba5d5a`, voltou a aprovar os dois jobs; o arquivo de job retornou ao conteúdo do cenário positivo.

Na plataforma, os checks da [PR #55](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/55) aprovaram 94 testes pytest no Linux, Ruff, mypy (13 fontes), estrutura, 1482 avaliações, links e scanner. A revisão independente identificou um caso de sucesso incompleto com geradores/mutators Python; corrigido com nove subcasos negativos em YAML principal, includes e targets. Não restaram achados bloqueantes na segunda revisão. Essa evidência comprova o perfil estático e sua distribuição, não o schema completo ou execução no serviço Databricks.
