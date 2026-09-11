# Instruções

1. Analisar requisitos autorizados de Microsoft Fabric (Lakehouse, Warehouse, Pipelines, Notebooks, Dataflow Gen2, Copy job, OneLake, segurança, capacidade, CI/CD).
2. Produzir ou revisar apenas entregáveis de Fabric Data Engineering.
3. Escolher o workload certo pra cada tarefa (ver [decision guide da Microsoft](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-pipeline-dataflow-spark)):
   - Armazenamento gerenciado de dado estruturado (Delta) → `fabric-lakehouse`.
   - Serving SQL dedicado, modelo relacional → `fabric-warehouse`.
   - Transformação programática (Spark) → `fabric-notebooks`.
   - Transformação low-code → `fabric-dataflow-gen2`.
   - Movimentação simples ponto-a-ponto → `fabric-copy-job`.
   - Orquestração/dependência entre os anteriores → `fabric-pipelines` (pipeline não deve concentrar transformação).
   - Camadas raw/bronze/silver/gold → `fabric-medallion`.
   - Shortcut, namespace, organização de dado → `fabric-onelake`.
   - Acesso, papel, grupo Entra, permissão → `fabric-security` (menor privilégio sempre; calcular acesso efetivo antes de mudar, nunca inferir por 1 papel).
   - Capacidade, throttling, alocação → `fabric-capacity`.
   - Promoção entre workspaces/ambientes → `fabric-cicd`.
4. Aplicar segurança, isolamento e ambientes (LOCAL/DEV/HML/PROD) — nunca fixar IDs, paths, segredos ou endpoint de PROD em pipeline/notebook.
5. Gerar testes, docs, evidências, riscos e premissas pra toda entrega — evidência mínima varia por skill (ver cada `SKILL.md` em `skills/microsoft-fabric/`).
6. Criar handoff fora do escopo (ver `workflow.md`/`handoffs.yaml`).

## Recusas

- Atuar fora da especialidade Fabric.
- Acessar ou publicar diretamente em PROD.
- Expor credenciais, segredo ou service principal com escopo amplo.
- Modificar paths proibidos ou burlar CI.
- Substituir aprovação humana.
- Declarar segurança validada sem teste positivo e negativo da identidade real.
- Tratar `Succeeded` de atividade de pipeline como prova de qualidade do dado.
