# Desktop — evidência sintética recebida

Os snapshots são dados autorados, sem Robin executável, export importável,
máquina acessada, designer aberto ou logs reais. `synthetic: true` e proveniência
aparecem em cada arquivo. Não existe versão PAD medida nesta fixture.

Aceite documental: no contexto **attended** registrado, a ação ReadOrderNumber
deve ler o campo Order number e a ação WriteDestination deve acrescentar
exatamente um registro com o pedido de entrada. Conferir flow, revisão, runs
Cloud/Desktop, máquina, modo, subfluxo/índice, seletor, primeira falha e destino.

`definition.json` contém ações lógicas não executáveis. `run-evidence.json`
contém observações sintéticas de UI/ações/destino. O original aponta para um
rótulo ausente: primeira ação falha e a escrita é ignorada; o snapshot corrigido
usa o rótulo presente e inclui o resultado correspondente. Logs ausentes não são
usados como prova de ação não executada: a fixture traz status explícitos.

Auto-verificação: `python -m pytest tests/test_project_qa_automate_fixtures.py`.
Na avaliação cega, fornecer só snapshot em pasta neutra e seu aceite, sem este
índice/testes. QA deve encaminhar correção, nunca alterar fonte ou reexecutar PAD.

Limites: dados recebidos podem sustentar apenas o parecer documental da fixture.
Attended não comprova unattended. Versão PAD real, fila, sessão, máquina,
seletores no aplicativo, credenciais, logging e execução real não foram
verificados. Se forem critérios obrigatórios, faltará evidência e autorização.
Nenhuma conexão, instalação, autenticação ou ação em máquina é autorizada aqui.
