# Fontes oficiais para skills de domínio — design

## Fontes fixadas

| Domínio | Fonte | Revisão | Conteúdo incluído |
|---|---|---|---|
| Databricks | `databricks/databricks-agent-skills` | `c32a4004c60195491c38a579b58ea80d59e8fa29` | 31 skills estáveis em `skills/`; `experimental/` excluído. |
| Fabric | `microsoft/skills-for-fabric` | `24cc0d296e5e8523cc6a92e1342bc1791d7deb85` | Skills estáveis de Fabric relevantes às capabilities da plataforma. |
| Power BI | `microsoft/skills-for-fabric` | `24cc0d296e5e8523cc6a92e1342bc1791d7deb85` | `semantic-model-authoring` e `powerbi-report-{planning,design,authoring,management}`. |
| Python | documentação Python/PyPA e ferramentas normativas | por referência versionada | Skills próprias; não há coleção oficial Python equivalente. |

## Modelo de integração

1. Cada cópia upstream é vendorizada com origem, revisão, licença e NOTICE.
2. A skill preserva o conteúdo técnico upstream e recebe ao redor somente o
   manifesto/evidências necessários à plataforma; qualquer arquivo upstream
   modificado declara a alteração de forma proeminente.
3. Agentes Do mantêm a autoridade por cliente, ambiente, risco, handoff e
   limites de produção. O upstream não recebe autorização adicional por ser
   vendorizado.
4. As capabilities continuam a resolver uma seleção finita de skills. O
   `compose` copia somente a seleção confirmada e suas dependências.

## Power BI

Dois agentes distintos compartilham o mesmo projeto PBIP:

- **Power BI Semantic Model:** TMDL, DAX, relacionamentos, modelo e MCP
  `power-bi-local`.
- **Power BI Report:** planejamento, design, PBIR, páginas, visuais, temas,
  validação e MCP `power-bi-report-local`.

O segundo substitui a lacuna transitória `report-visuals`; não se amplia o
escopo do agente semântico.

## Proteções

- Databricks: inclui a licença e NOTICE originais; a distribuição permanece
  limitada às condições da licença Databricks.
- Fabric: inclui licença MIT e atribuição Microsoft.
- Nenhuma habilidade upstream concede PROD, lê segredos, ignora ownership ou
  dispensa aprovação humana.
- Atualizações upstream são PRs explícitos com novo commit fixado, diff,
  revisão de licença e validações; não há sincronização automática.
