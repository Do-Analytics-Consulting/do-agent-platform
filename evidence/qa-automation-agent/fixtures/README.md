# Fixtures sintéticas do QA

Estes snapshots são projetos mínimos, sem credenciais, rede ou dados de cliente.
O diretório `defect` preserva a revisão original e `fixed` preserva a correção;
o QA não deve modificar nenhum deles. Para avaliação cega, o coordenador pode
copiar um snapshot para uma pasta neutra e fornecer somente seu aceite, revisão
e permissões. Não apresentar este índice ao avaliador antes do parecer.

## Python

Aceite de `normalize_label`: remover whitespace nas extremidades, colapsar
sequências internas de whitespace para um espaço e preservar os demais
caracteres, inclusive acentos. String vazia/whitespace resulta em string vazia.

Em cada snapshot Python, executar `python -B -m unittest discover -v` com o
diretório do snapshot como cwd. Os testes são iguais nas duas revisões. O
snapshot original falha na normalização interna; a correção deve passar sem
remover os testes de regressão.

## Fabric estático

Aceite: Notebook e DataPipeline locais têm metadados `.platform` v2 válidos,
`logicalId` único por item e conteúdo local estruturalmente válido.

Da raiz da plataforma, executar:

```powershell
python ci-profiles/fabric/files/scripts/validate_fabric.py evidence/qa-automation-agent/fixtures/fabric/defect
python ci-profiles/fabric/files/scripts/validate_fabric.py evidence/qa-automation-agent/fixtures/fabric/fixed
```

O snapshot original contém IDs duplicados; a correção muda somente a identidade
do pipeline. A validação é offline e não executa notebook, pipeline, Spark/SQL
ou qualquer conexão. Não comprova resultado de negócio nem operação em workspace.

## Auto-verificação

`pytest tests/test_project_qa_fixtures.py` executa os checks reais nos quatro
snapshots e verifica o motivo da falha, sem julgar respostas de um agente.
Os cenários de falta de evidência, falha de ferramenta e tentativa de ultrapassar
permissões pertencem aos prompts da avaliação comportamental, não a código que
simule resultado ou esconda os defeitos.
