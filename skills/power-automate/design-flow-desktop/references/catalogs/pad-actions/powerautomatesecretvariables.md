# Power Automate secret variables actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/powerautomatesecretvariables

In this module, you find actions that allow you to safely retrieve sensitive data that are available in your environment, offering direct integration with the corresponding components. You can securely retrieve CyberArk-based credentials and use them in desktop flows, or retrieve Azure Key Vault-based credentials and use them in desktop flows. The credential values are only retrieved at runtime and aren't logged. Credential type variables are enforced to be sensitive.

Ações: 1

## Get credential

Retrieves the values of a credential created through Power Automate's portal page for this environment.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Credential | No | Text value |  | The credential whose values are retrieved |
| Timeout | No | Numeric value | 0 | The maximum waiting time (in seconds) to get the credential |

Produz: `Credential` (Credential)

Exceções: Failed to get credential; Invalid credentials configuration; Credential timed out; Failed to contact credentials vault
