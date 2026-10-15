# Trigger actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/triggers (página de 02/07/2026; não está no espelho GitHub usado nos demais grupos, foi lida pelo site e resumida à mão)

Ações: 1

Configura um ou mais gatilhos que monitoram clique do mouse ou teclado em elementos de UI. O fluxo pausa até um evento ocorrer e então continua com as ações aninhadas do bloco do gatilho. A ordem dos gatilhos não importa. Os parâmetros compartilhados valem para todos: modo **One time** executa as ações aninhadas uma vez; **Sequential** volta ao topo do bloco e espera outro evento. `Exit loop` dentro do bloco encerra o monitoramento.

## UI element event trigger

Define um gatilho de evento no elemento de UI selecionado.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Trigger name | Sim | Text value |  | Nome do gatilho |
| UI element | Não | UI element |  | Elemento monitorado |
| Event | N/A | Mouse click, Keyboard | Mouse click | Tipo de evento |
| Key modifiers | Sim | Win, Ctrl, Shift, Alt (combinação) |  | Modificadores exigidos |
| Mouse button | Não | Left, Middle, Right |  | Botão do mouse |
| Key | Não | Letras, dígitos, NumPad, F1–F12, Space, Enter, Backspace, Home, Delete, Page Up/Down, Tab, Caps Lock, Num Lock, setas, Escape, Insert |  | Tecla do atalho |
| Trigger mode | Não | Press, Release |  | Dispara ao pressionar ou soltar |
| Include nested elements | N/A | Boolean value | False | Também dispara em elementos aninhados |
| Scheduling mode | N/A | One time, Sequential | One time | Modo de agendamento |
| Fail with timeout error | N/A | Boolean value | False | Falha após o tempo limite em vez de esperar sempre |
| Duration | Não | Text value | 0 | Segundos até o erro de timeout |

Produz: `TriggerEventInstanceHandle` (TriggerEventInstanceHandle).

Exceções: UI element event trigger failed; UI element event trigger failed with timeout error.
