# Cloud — evidência sintética recebida

Os snapshots são dados autorados para avaliação do reviewer, não exports
importáveis, histórico coletado do Power Automate ou execução de conectores.
`synthetic: true` e a proveniência aparecem em cada arquivo.

Aceite: para o pedido recebido no gatilho, a ação deve escrever exatamente um
registro com o mesmo `order_id` no destino. Conferir flow/run/revisão, ação,
entradas/saídas e observação do destino; status `Succeeded` isolado não prova
esse aceite. A referência do cliente é outro campo, não o número do pedido.

`definition.json` descreve somente o mapeamento lógico da ação.
`run-evidence.json` apresenta a execução e a observação fictícias do destino.
O snapshot original mapeia a referência do cliente para o número do pedido; a
correção usa o campo de pedido. Runs distintos identificam as revisões.
O reviewer não modifica nenhum snapshot nem reenvia o flow.

Auto-verificação: `python -m pytest tests/test_project_qa_automate_fixtures.py`.
Para avaliação cega, copiar só um snapshot para nome neutro e fornecer o aceite;
não apresentar este índice ou os testes que conhecem a mutação.

Limites: prova capacidade de analisar evidência sintética recebida, não acesso
ao serviço, execução real, conexão, DLP, idempotência ou publicação. Se o aceite
exigir essas verificações, faltará evidência e acesso autorizado. Não instalar,
autenticar, reenviar execução ou assumir que a escrita foi feita no mundo real.
