# Status da plataforma

Atualizado em 2026-10-16. Referência de código: `main` em `8e28568`, após a
[PR #51](https://github.com/Do-Analytics-Consulting/do-agent-platform/pull/51).
Este registro distingue publicação, configuração local e validação operacional.

## Inventário e maturidade

O [catálogo](../catalog.yaml) registra 34 agentes, 248 skills e 11 MCPs.
O [registro MCP](../mcp/registry.yaml) contém sete servidores `active` e quatro
`planned`. Esses estados indicam disponibilidade na plataforma; instalação,
autenticação e execução continuam sendo verificadas no host e no projeto.

| Frente | Estado publicado | Limite de evidência |
| --- | --- | --- |
| Power BI Semantic Model e Report | Capabilities e agentes ativos; MCPs locais de modelo e PBIR ativos. | Autoria e acesso dependem do modelo/projeto selecionado e da configuração local. |
| Microsoft Fabric | Capability ativa; Fabric Local e Fabric Core ativos. | OAuth, workspace e permissões Fabric são verificados separadamente. |
| Databricks | Capability ativa; MCP local ativo, configurado por projeto. | Perfil CLI e autenticação precisam corresponder ao cliente e workspace. |
| Database Foundation e Workloads | Capabilities e agentes ativos para orientação e composição. | A ativação não provisiona engine, conexão ou MCP de banco. |
| Python | Capability e agente ativos. | CI de software aguarda escolha de uma stack piloto. |
| Power Automate | Capability, agente, oito skills, FlowAgent e MCP Desktop ativos. | Robin, seletores, conexões, abertura no PAD e execução exigem evidência por cenário. |
| Flask, Frontend, Infrastructure, UX e Design System | Agentes de descoberta ainda `planned`. | Detectar intenção não autoriza ativação nem comprova implementação operacional. |

## Entregas recentes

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

## Conferência do projeto PAD de teste

Em 2026-10-16, o responsável relatou sucesso no projeto local `PAD-teste`.
A inspeção de configuração confirmou capability Power Automate ativa, FlowAgent
e MCP Desktop habilitados, com aliases marcados `ready` pelo contexto resolvido.

O projeto foi materializado no snapshot `ac7c69b`, anterior à PR #51. Seus arquivos
ainda declaram perfil MCP `read-only` e escrita apenas em `docs/deliverables/**`.
O relato não é aceite dos novos padrões gerais de escrita. Nesta conferência não
foi feita nova gravação Dataverse, inspeção no designer ou execução do fluxo.

O registro global do MCP Desktop nesta máquina aponta para o código local,
e `server.js`/`dataverse.js` coincidem com a referência de `main` acima. O snapshot
e as permissões de um projeto são uma camada distinta do servidor global.
Os [limites do MCP Desktop](../mcp/servers/power-automate-desktop/README.md)
continuam aplicáveis: sem criação/publicação/execução de fluxo; restauração
por `changeId` depende da memória do processo.

## Próximos passos

1. Atualizar de forma revisada a governança do PAD de teste e validar os padrões
   pós-PR #51 em criação e adoção. Preservar capabilities e ajustes do cliente;
   não substituir `.ai/` inteira nem tratar mudança de commit como migração.
2. Registrar evidência sanitizada por cenário PAD: leitura, prévia, gravação,
   abertura no designer e execução como etapas distintas. Validar variantes
   Robin sob demanda; manter seletores e destinos dependentes do usuário.
3. Validar instalação e operação Desktop em segunda máquina autorizada.
4. Concluir pilotos Cloud/Desktop e integração por solução antes de ampliar
   as alegações de cobertura operacional; escolher stack para CI de software.
5. Encerrar worktrees e branches já integrados após preservar alterações locais;
   o checkout principal ainda contém trabalho não commitado.

As specs e o roadmap de sessão ficam em `.specs/` local, fora do Git. Este arquivo
é o status compartilhado; o [resumo gerado](implementation-summary.md) apresenta
o inventário e não substitui um relatório de testes ou UAT.
