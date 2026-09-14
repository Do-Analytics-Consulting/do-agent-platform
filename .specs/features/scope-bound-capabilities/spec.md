# Capabilities vinculadas ao escopo do projeto

**Status:** Approved

## Objetivo

Fazer com que um projeto cliente contenha apenas capabilities efetivamente autorizadas para seu escopo e impedir que o runtime trate uma lacuna conhecida da plataforma como se estivesse coberta por uma capability ativa próxima.

## Requisitos

- **SCOPE-01:** o bootstrap deve gravar no projeto somente as capabilities-base ativas do template; capabilities tecnológicas não escolhidas não devem aparecer como `planned`.
- **SCOPE-02:** `compose` deve continuar adicionando e ativando somente a capability confirmada por descoberta ou intenção registrada.
- **SCOPE-03:** `resolve` deve bloquear uma tarefa cuja intenção contenha lacuna conhecida aplicável, com mensagem que identifique a lacuna.
- **SCOPE-04:** tarefa de modelo semântico Power BI continua resolvível; tarefa de páginas, visuais, dashboard, PBIR ou temas deve ser bloqueada enquanto `report-visuals` não tiver capability ativa.
- **SCOPE-05:** `.ai/agent-platform.yaml` e `.ai/project-intent.yaml` devem registrar a versão do catálogo do snapshot usado pelo bootstrap.
- **SCOPE-06:** a documentação do plugin deve orientar que capabilities não selecionadas são omitidas do projeto e que lacunas não podem ser contornadas com recomendações manuais não governadas.

## Fora do escopo

- Criar a capability e o agente `power-bi-report`.
- Configurar credenciais, MCPs ou serviços reais.
- Alterar projetos cliente já existentes sem confirmação explícita do responsável.

## Aceite

- Projeto novo sem intenção contém apenas `token-efficiency` e `brand`.
- Após compor Databricks e Power BI, o projeto contém somente as duas capabilities e as bases ativas.
- `resolve` bloqueia pedido de visuais, mas aceita revisão de DAX.
- O metadado de versão do projeto é igual ao `catalog.yaml` do snapshot.
- Gates locais passam.
