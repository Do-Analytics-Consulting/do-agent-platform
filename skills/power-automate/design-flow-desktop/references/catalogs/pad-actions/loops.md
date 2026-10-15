# Loop actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/loops

Use loops to automate repetitive sections of your desktop flows and avoid running the same actions multiple times. The following list presents some useful applications and features of loops: * Use simple loops to perform a specific number of repetitions and iterate through data. * Deploy **Loop condition** to repeat actions until a condition is met. * Iterate through the items of a list using **For each** loops. * Explicitly end loops when required. To find more information on how to use loops, go to Use loops.

Ações: 5

## Exit loop

Terminates the loop and the flow resumes at the next action or statement following the loop.

## For each

Iterates over items in a list, data table or data row, allowing a block of actions to be executed repeatedly.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Value to iterate | No | * |  | Enter a list, data row, or data table value to iterate through it. |

Produz: `` (*)

## Loop

Iterates a block of actions for a specified number of times

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Start from | No | Numeric value |  | Set the starting point of the loop counter. |
| Increment by | No | Numeric value |  | Set the increment that the loop counter variable is increased by. |
| End to | No | Numeric value |  | Set the ending point of the loop counter. |

Produz: `` (*)

## Loop condition

Iterates a block of actions as long as a specified condition proves to be true.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Operator | N/A | Equal to (=), Not equal to (<>), Greater than (>), Greater than or equal to (>=… | Equal to (=) | Choose the relationship of first operand to second operand. |
| First operand | No | * |  | Enter a value name defined by a previous action, text, number or expression to compare with the second operand. |
| Second operand | No | * |  | Enter a value name produced by a previous action, text, number or expression to compare with the first operand. |

## Next loop

Forces the next iteration of the block to take place, skipping any actions in between.
