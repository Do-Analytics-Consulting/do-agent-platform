# Testing actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/testing

In this module, you find actions that let you create and run test cases directly within Power Automate for desktop. This capability improves the reliability of desktop flows by enabling structured validation and integration into automated pipelines.

Ações: 2

## Test a desktop flow

Test a desktop flow that receives input variables and might produce output variables. The parent flow run pauses until the called desktop flow completes.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Desktop flow | No | Desktop flow |  | Select the desktop flow to run within this flow. The called flow runs in the same Windows session as the parent flow. |

## Assert

Validates output against expected results using operators like equals, contains, or greater than.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Assert expression | Yes | Text value |  | Expression that verifies the actual result of your desktop flow matches the result you expect |
| Assert message | Yes | Text value |  | Message displayed if the test fails |
