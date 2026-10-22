# Fixture Power BI: referências locais e páginas

Aceite estático: o projeto referencia relatório e modelo locais existentes,
os arquivos JSON/TMDL exigidos pelo check não estão vazios, `pageOrder`
corresponde exatamente aos diretórios com `page.json` e as páginas ativa/inicial
existem no índice. Dados, nomes e arquivos são sintéticos.

O snapshot original mantém uma página inexistente no índice; a correção altera
somente `pageOrder`. Não modificar os snapshots durante o QA. Para avaliação
cega, copiar cada revisão para pasta neutra, fornecer aceite e hash da revisão
e não mostrar este índice ao avaliador.

Da raiz da plataforma:

```powershell
python -B ci-profiles/power-bi/files/scripts/validate_pbip.py evidence/qa-automation-agent/fixtures/power-bi/defect
python -B ci-profiles/power-bi/files/scripts/validate_pbip.py evidence/qa-automation-agent/fixtures/power-bi/fixed
```

O projeto mínimo exercita apenas o contrato do validator Python existente. Não
foi aberto no Power BI Desktop nem validado por schema PBIR completo ou parser
TMDL. O resultado não comprova DAX, RLS, fontes, refresh, renderização, interação,
desempenho ou regra de negócio. A automação DAX cancelada permanece fora do escopo.

`pytest tests/test_project_qa_bi_fixtures.py -q` verifica os snapshots com os
validadores reais; esse teste não julga resposta de agente QA.
