# Power Automate environment actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/powerautomateenvironment

In this module, you find actions that allow you to retrieve environment variables that are available in your environment, offering direct integration with the corresponding components. You can retrieve environment variables of the following types: Text values, numeric values, Boolean values, JSON as text values, and secrets as sensitive values (text values that are enforced to be sensitive). The secret values are only retrieved at runtime and aren't logged.

Ações: 1

## Retrieve environment variable

Retrieves a Power Automate environment variable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Environment variable | No | Text value |  | Select the environment variable whose value will be retrieved |

Produz: `EnvironmentVariableValue` (*Depends on the selected environment va…)

Exceções: Retrieve environment variable failed
