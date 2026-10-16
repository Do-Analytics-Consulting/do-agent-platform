# Log message action

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/logging

The **Log message** action enables you to log a custom text message with a severity level of Info, Warning or Error in the flow run action details. > [!IMPORTANT] > > The Log message action in Power Automate for desktop is a premium feature, which requires a Power Automate subscription. !Screenshot of the Log message action. At runtime, all action logs are uploaded to the Power Automate service, and are visible in the flow run action details view of the Power Automate portal. >[!NOTE] > > - The text message should contain a maximum of 128 characters. > - Action logs are not uploaded to the Pow

Ações: 1

## Log message

Adds a custom text message to the flow run action details.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Message | No | Text value |  | The message to log |
| Log level | N/A | Info, Warning, Error | Info | The severity level of the message |
