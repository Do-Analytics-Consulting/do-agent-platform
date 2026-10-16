# Power Platform actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/power-platform (página de 12/10/2026; não está no espelho GitHub usado nos demais grupos, foi lida pelo site e resumida à mão)

Ações: 1

## Run Power App

Abre um Power App a partir do fluxo desktop e cria um canal de comunicação entre os dois. O fluxo passa entradas ao app, recebe saídas e o app pode acionar subfluxos do fluxo.

Requisitos: PAD 2.68 ou superior, só em nuvens públicas, Power Apps no mesmo ambiente e Edge WebView2 Runtime instalado.

Uso:
- Crie subfluxos **locais**; o nome começa com letra, só caracteres latinos, sem espaços (senão não aparecem no Power Apps Studio).
- No Power Apps o objeto `PowerAutomateDesktop` expõe os subfluxos: `PowerAutomateDesktop.NomeDoSubfluxo(entrada1, ...).VariavelDeSaida`.
- O PAD devolve todas as saídas como texto; no app é preciso converter (`Value`, `Boolean`, `ParseJSON` para objetos e listas).
- A ação termina quando o usuário fecha a janela do Power Apps ou o fluxo é parado.

Limites: chamadas de subfluxo são sequenciais; publicações levam um tempo para propagar; pode haver pedido de login.

Os parâmetros da ação (seleção do app, abrir app) não estão tabelados na página.
