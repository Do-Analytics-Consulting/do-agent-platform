---
name: do-context-retrieval
description: Localiza somente os arquivos, trechos e fontes necessários para executar uma tarefa. Use ao explorar repositórios, documentação, logs, MCPs ou resultados de busca sem carregar contexto amplo.
---

# Do Context Retrieval

## Fluxo

1. Definir as perguntas factuais que precisam ser respondidas.
2. Pesquisar nomes e ocorrências com `rg --files` e `rg -n`; preferir recursos locais/MCP antes da web.
3. Selecionar inicialmente até 3 arquivos e ler apenas os trechos relevantes.
4. Registrar fatos como `arquivo:linha → conclusão`, sem copiar blocos inteiros.
5. Expandir a busca somente quando uma lacuna impedir a próxima decisão.
6. Parar quando houver evidência suficiente para executar ou responder.

## Orçamento padrão

- Até 8 caminhos candidatos e 3 arquivos lidos na primeira rodada.
- Até 120 linhas por trecho; usar intervalos menores quando possível.
- Agrupar buscas independentes em uma chamada.
- Não reler conteúdo já resumido, salvo conflito ou mudança no arquivo.

Exceder o orçamento somente quando precisão, segurança ou pedido explícito exigirem.

## Saída

Entregar um mapa curto com fatos confirmados, referências, lacunas bloqueantes e próxima leitura necessária. Não narrar buscas descartadas.
