# Status da plataforma

Atualizado em 2026-11-06. O histórico abaixo inclui entregas até a
[PR #61](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/61).
Este registro distingue publicação, configuração local e validação operacional.

Entregue na [PR #60](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/60):
reviewer transversal `project-qa`, skill `do-project-qa` e composição explícita,
com testes de integração e fixtures locais Python/Fabric estático. O
[guia de QA](project-qa.md) e as [evidências](../evidence/qa-automation-agent/validation.md)
distinguem a cobertura comprovada dos limites operacionais.

## Inventário e maturidade

O [catálogo](../catalog.yaml) nesta branch registra 34 agentes, 272 skills e 11 MCPs.
O [registro MCP](../mcp/registry.yaml) contém sete servidores `active` e quatro
`planned`. Esses estados indicam disponibilidade na plataforma; instalação,
autenticação e execução continuam sendo verificadas no host e no projeto.

| Frente | Estado publicado | Limite de evidência |
| --- | --- | --- |
| Power BI Semantic Model e Report | Capabilities e agentes ativos; MCPs locais de modelo e PBIR ativos. | Autoria e acesso dependem do modelo/projeto selecionado e da configuração local. |
| Microsoft Fabric | Capability ativa; Fabric Local e Fabric Core ativos; CI estrutural de Notebook e DataPipeline validado em piloto DEV. | OAuth, workspace, permissões e execução Fabric são verificados separadamente. |
| Databricks | Capability ativa; MCP local ativo, configurado por projeto; CI estático de bundles com jobs locais validado em piloto DEV. | Perfil CLI, autenticação, schema completo e execução no workspace são verificados separadamente. |
| Database Foundation e Workloads | Capabilities e agentes ativos para orientação e composição. | A ativação não provisiona engine, conexão ou MCP de banco. |
| Python | Capability e agente ativos. | CI de software aguarda escolha de uma stack piloto. |
| Power Automate | Capability, agente, oito skills, FlowAgent e MCP Desktop ativos. | Robin, seletores, conexões, abertura no PAD e execução exigem evidência por cenário. |
| Flask | Agente e 21 skills `active` propostos na PR #62; aceitação e merge pendentes. | Composição exige projeto/cliente/ambiente confirmados; fixture local não comprova serviço de cliente nem libera PROD. |
| Frontend, Infrastructure, UX e Design System | Agentes de descoberta ainda `planned`. | Detectar intenção não autoriza ativação nem comprova implementação operacional. |

## Entregas recentes

- [PR #55](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/55):
  perfil CI Databricks distribuído e validado em repositório DEV sintético,
  com execução positiva, mutação negativa e recuperação. Valida um subconjunto
  estático de bundles; não executa jobs nem acessa workspace.
- [PR #54](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/54):
  perfil CI Fabric distribuído e validado em repositório DEV sintético, também
  com execução positiva, mutação negativa e recuperação. Valida estrutura de
  Notebook e DataPipeline; não executa itens no serviço.
- [PR #48](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/48):
  comando `ci` e perfil Power BI publicados. A materialização em segundo
  repositório DEV e os jobs remotos `pbip` e `secrets` passaram; fontes e limites
  estão em [CI por projeto](project-ci-validation.md). O perfil valida estrutura
  PBIP e parsing TMDL; não executa DAX, consulta fontes ou publica relatórios.
- [PR #49](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/49):
  descoberta autônoma do endpoint Dataverse. O MCP Desktop aceita a origem da
  Web API; `provisioned: false` do FlowAgent não determina indisponibilidade
  do fluxo Desktop.
- [PR #50](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/50):
  removida a trava de escrita por tipo de ambiente Dataverse. A autorização
  vem da identidade Azure CLI e das permissões Dataverse; continuam a validação
  de fluxo PAD não gerenciado, ocorrência única, ETag e releitura.
- [PR #51](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/51):
  `init` e `adopt` sem `.ai/` recebem permissões gerais de leitura/escrita no
  próprio projeto em local/dev, inclusive `.ai/` e `.github/`, e perfil MCP
  `development`. Segredos são proibidos por `never_access`/`never_modify` e a
  política mantém produção sem escrita. Projetos com `.ai/` preexistente
  preservam a configuração e precisam de migração revisada.

As permissões do projeto são declarativas: orientam os agentes e são verificadas
nas rotinas que as consomem, como `ci`. Elas não substituem o sandbox do cliente
MCP, as permissões da identidade no serviço nem os controles próprios de cada
servidor. Selecionar `local` descreve o contexto do projeto, não torna local o
recurso remoto que uma ferramenta acessa.

## Qualidade antes de distribuir

O `Code Health` do Repowise avalia principalmente os arquivos de código analisados;
não mede a qualidade das instruções em Markdown/YAML nem a execução dos agentes.
Para distribuir a plataforma, os gates relevantes são a validação de manifestos,
schemas, catálogo e dependências (`validate_all.py`), os links, o scan de segredos,
os testes do runtime e dos perfis de CI. `run_evaluations.py` confirma a estrutura
dos casos de avaliação, mas não executa agentes; a avaliação comportamental segue
o [protocolo próprio](agent-evaluation.md).

O runtime possui testes para bootstrap, composição, permissões e aprovação de MCP.
A regressão de falha do instalador de MCP de projeto confirma que o kit copiado é
removido e que não há recibo de instalação quando o comando falha. Uma nota de
manutenibilidade isolada não substitui esses testes nem justifica refatorar o
scaffold sem comportamento a preservar e evidência de risco.

## PAD concluído por aceite do responsável

Em 2026-10-16, após o teste local, o responsável determinou: "Considere, PAD
finalizado." A frente Desktop está encerrada no escopo entregue. Migração do
projeto de teste, segunda máquina e cenários adicionais deixam de ser gates
para esse encerramento; podem ser tratados quando houver nova demanda.

Em 2026-10-16, o responsável relatou sucesso no projeto local `PAD-teste`.
A inspeção de configuração confirmou capability Power Automate ativa, FlowAgent
e MCP Desktop habilitados, com aliases marcados `ready` pelo contexto resolvido.

O projeto foi materializado no snapshot `ac7c69b`, anterior à PR #51. Seus arquivos
ainda declaram perfil MCP `read-only` e escrita apenas em `docs/deliverables/**`.
Essa configuração histórica foi preservada na conferência. O encerramento foi
aceito pelo responsável; não houve nova gravação Dataverse, inspeção no designer
ou execução pelo agente durante o registro desse aceite.

Na conferência de 2026-10-16, o registro global do MCP Desktop nesta máquina
apontava para o código local, e `server.js`/`dataverse.js` coincidiam com
`main` em `8e28568`. O snapshot e as permissões de um projeto são uma camada
distinta do servidor global.
Os [limites do MCP Desktop](../mcp/servers/power-automate-desktop/README.md)
continuam aplicáveis: sem criação/publicação/execução de fluxo; restauração
por `changeId` depende da memória do processo.

## Próximos passos

1. Escolher stack e projeto piloto para o próximo perfil de CI de software.
   Os perfis Power BI, Fabric e Databricks já estão entregues em seus escopos estáticos.
2. Tratar novos cenários Cloud e integração por solução quando solicitados;
   não são pendências para encerrar o PAD aceito.
3. Executar avaliação comportamental registrada das skills transversais revisadas
   e continuar a revisão das outras skills ativas antes de apresentar o catálogo
   completo como cobertura operacional.

O [protocolo de avaliação](agent-evaluation.md) separa a checagem estrutural do
corpus no CI da avaliação comportamental ainda dependente de execução registrada.

As specs e o roadmap de sessão ficam em `.specs/` local, fora do Git. Este arquivo
é o status compartilhado; o [resumo gerado](implementation-summary.md) apresenta
o inventário e não substitui um relatório de testes ou UAT.
