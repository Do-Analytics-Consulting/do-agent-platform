# Fontes oficiais para skills de domínio — especificação

**Status:** In progress

## Objetivo

Elevar a profundidade técnica de Databricks, Microsoft Fabric e Power BI usando
as coleções oficiais, sem abrir mão da governança, da instalação seletiva por
projeto e das proteções de cliente/ambiente da Do Analytics.

## Requisitos

- **SOURCE-01:** Databricks deve usar somente as skills estáveis do snapshot
  `c32a4004c60195491c38a579b58ea80d59e8fa29` de
  `databricks/databricks-agent-skills`; experimentais ficam excluídas.
- **SOURCE-02:** Fabric e Power BI devem usar o snapshot
  `24cc0d296e5e8523cc6a92e1342bc1791d7deb85` de
  `microsoft/skills-for-fabric`, selecionando apenas os bundles que correspondam
  às capabilities disponibilizadas pela plataforma.
- **SOURCE-03:** Licenças, NOTICE, origem, revisão e arquivos modificados devem
  acompanhar qualquer conteúdo redistribuído.
- **SOURCE-04:** A plataforma deve separar Power BI Semantic Model de Power BI
  Report, com agente e capability próprios para PBIP/PBIR, incluindo o MCP
  `power-bi-report-local`.
- **SOURCE-05:** Projetos cliente continuam recebendo somente capabilities
  confirmadas; conteúdo upstream não é materializado indiscriminadamente.
- **SOURCE-06:** Python permanece uma capability própria, fortalecida por fontes
  normativas em vez de ser atribuída falsamente a uma coleção oficial inexistente.
- **SOURCE-07:** Cada integração precisa de testes de catálogo, roteamento,
  licença, materialização e limites de escopo.

## Fora de escopo

- Skills experimentais upstream.
- Operações em produção ou segredos reais.
- Atualização automática sem revisão humana de upstream.
