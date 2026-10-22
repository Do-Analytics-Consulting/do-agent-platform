# Matriz de cobertura

Matriz de verificações reutilizáveis; todas as frentes começam não comprovadas
para este candidato. Registre a cobertura efetivamente demonstrada por revisão,
ambiente, método e evidência; status de catálogo não substitui avaliação.

Automática: check determinístico existente. Assistida: revisão/operação por
agente ou especialista autorizado. Humana: validação pelo responsável. O aceite
do projeto determina quais são obrigatórias. Não ampliar ferramentas por esta
matriz; ausência de skill, acesso ou competência gera lacuna e handoff.

| Frente | Automática existente | Assistida / humana | Dependências e evidências | Limites |
| --- | --- | --- | --- | --- |
| Power BI | Perfil CI Power BI: referências PBIP/PBIR/JSON e desserialização TMDL. | Especialista/analista confere medidas, filtros, RLS, interação e negócio. | Logs workflow/run/job/commit; engine autorizada, resultados e capturas para semântica/visual. | Estrutura não prova DAX, RLS real ou renderização; automação DAX cancelada não é reaberta. |
| Fabric | Perfil CI Fabric: `.platform` v2, IDs e estrutura local Notebook/DataPipeline. | Especialista confere reconciliação, smoke e resultado no workspace. | Runtime do perfil, fixtures e logs; workspace/identidade autorizados para execução real. | Offline não prova Spark/SQL, fonte, conexão, capacidade ou execução do pipeline. |
| Databricks | Perfil CI Databricks: YAML de bundle, includes/paths e jobs notebook/Python locais, unicidade/grafo. | Especialista confere execução e dados no workspace. | Python/PyYAML do perfil e logs/run/commit; CLI/MCP autorizado e resultados remotos para runtime. | Modos não suportados falham explicitamente; não prova deploy, Spark/SQL nem negócio. |
| Power Automate Cloud | Sem perfil CI distribuído; usar checks do projeto se existentes. | Especialista revisa gatilho, runAfter, primeira falha e destino; responsável confirma negócio. | FlowAgent do especialista, ambiente/versão, flow/run IDs, ações e resultado sanitizado. | Run verde não prova destino/negócio; reenvio pode duplicar efeitos e requer autorização. |
| Power Automate Desktop | Sem perfil CI distribuído; validação de definição disponível ao especialista. | Conferir ação/seletor, máquina, modo e destino com especialista/responsável. | Histórico/versão PAD e fluxo, máquina/run, attended/unattended, resultado observado. | Gravação/validação não prova designer ou execução; attended não prova unattended. |
| Backend/Python | Suíte do projeto via python-testing: sucesso, erro, borda e autorização. | Revisão de contrato/integração e resultado pelo especialista/responsável. | Runtime/framework adotado, comando/asserts/saída/commit; integrações em ambiente autorizado. | Sem perfil CI software novo; Flask/flask-testing continuam planned. |
| Frontend | Suíte já existente, somente com ferramentas e evidência autorizadas. | Interação, responsividade e acessibilidade por especialista e responsável. | Runtime/browser/framework existentes, ações, capturas e resultados identificados. | Frontend e frontend-testing planned; nenhuma prontidão operacional inferida. |
| Bancos | Checks existentes e autorizados do projeto; sem perfil CI engine genérico. | Foundation/Workloads: lógica, qualidade, invariantes e recuperação; operador verifica engine. | Engine/acesso confirmados; contagens, reconciliação e recuperação sanitizadas. | Foundation/Workloads ativos não provam engine; PostgreSQL/SQL Server/database-application planned; sem DDL por inferência. |

## Encaminhamento

Use o especialista ativo e autorizado para o domínio e o coordenador quando não
houver destinatário disponível. O QA não ganha os MCPs do especialista. Diante
de evidência insuficiente, mantenha o critério não verificado; não presuma sucesso
nem declare falha funcional apenas porque uma ferramenta falhou.

Primeiras avaliações propostas: Python + Fabric estático e composto. Proposta
não é cobertura comprovada nem escolha de projeto cliente. Fixtures não provam
engine/workspace, autenticação, operação remota ou aceite de negócio.
