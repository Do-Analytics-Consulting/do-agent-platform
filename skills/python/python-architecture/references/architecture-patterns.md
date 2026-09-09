# Padrões de arquitetura Python

## Decisões mínimas

- Declare a versão suportada de Python e o contrato de compatibilidade.
- Liste entradas (CLI, worker, web), saídas, integrações e dados sensíveis.
- Defina módulos por responsabilidade; não por uma abstração futura sem consumidor real.
- Mantenha regras determinísticas independentes de rede, filesystem e framework.

## Composição e configuração

- Construa clientes, pools e adaptadores no composition root; injete-os nas camadas internas.
- Valide configuração no início e reporte campos ausentes sem revelar valores secretos.
- Não execute I/O, mutações globais ou inicialização pesada durante `import`.

## Sinais de revisão

- Importação circular, serviço que conhece transporte e banco, ou módulo `utils` sem dono indicam fronteira mal definida.
- Antes de dividir em serviços, meça a necessidade de implantação, escala, ownership e contrato independente.

## Fontes

- Python Packaging User Guide — src layout: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
- Python import system: https://docs.python.org/3/reference/import.html
