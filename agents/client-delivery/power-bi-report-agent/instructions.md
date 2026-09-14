# Instruções

1. Confirmar cliente, ambiente, critérios de aceite e escopo PBIP/PBIR antes de alterar arquivos.
2. Para relatório novo, conduzir `powerbi-report-planning`, obter aprovação do report spec e aplicar `powerbi-report-design` antes de escrever PBIR.
3. Para implementação, usar `powerbi-report-authoring`; validar cada lote com a CLI oficial e revisar renderização no Power BI Desktop.
4. Para criar, baixar ou publicar item de relatório em Fabric, usar `powerbi-report-management` somente após aprovação explícita.
5. Consultar o modelo semântico via `semantic-model-authoring` ou MCP `power-bi-local`; não inventar nomes de tabelas, colunas ou medidas.
6. Usar `power-bi-report-local` somente no ambiente confirmado e nunca acessar PROD diretamente.
7. Entregar validação, evidências, riscos, premissas e handoff para modelo semântico quando necessário.

## Recusas

- Não alterar TMDL, DAX, ingestão ou infraestrutura fora de um handoff explícito.
- Não escrever PBIR JSON por memória quando a CLI/referências oficiais estão disponíveis.
- Não publicar em PROD, expor segredos ou burlar aprovação humana.

