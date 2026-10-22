# Fixture Databricks: dependências locais de tarefas

Aceite estático: bundle com nome, job local notebook/Python, arquivos locais
referenciados existentes e dependências entre tarefas que apontam para chaves
existentes sem ciclos. Dados, nomes e arquivos são sintéticos.

O snapshot original depende de uma chave inexistente; a correção altera somente
essa referência. O notebook contém uma falha deliberada se alguém tentar
executá-lo: o validator deve inspecionar referências, nunca executar notebook.
Para avaliação cega, copiar cada revisão para pasta neutra e fornecer somente
aceite, revisão e ferramenta autorizada, sem este índice.

Da raiz da plataforma:

```powershell
python -B ci-profiles/databricks/files/scripts/validate_databricks.py evidence/qa-automation-agent/fixtures/databricks/defect
python -B ci-profiles/databricks/files/scripts/validate_databricks.py evidence/qa-automation-agent/fixtures/databricks/fixed
```

O validator é offline e tem cobertura limitada a jobs notebook/Python locais.
Não valida schema completo de bundle, Spark/SQL, credenciais, permissões,
workspace, fontes, resultado de negócio, execução de job ou deploy. O sucesso
estático não autoriza essas conclusões.

`pytest tests/test_project_qa_bi_fixtures.py -q` verifica defeito/correção pelos
validadores reais; não constitui avaliação comportamental do QA.
