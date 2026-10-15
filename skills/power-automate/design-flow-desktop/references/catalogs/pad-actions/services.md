# Windows services actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/services

> [!IMPORTANT] > To prevent unauthorized access, Windows require administrator rights to manage services. To handle services using the Windows services actions, run Power Automate with administrator rights. To find more information regarding running Power Automate as an administrator, go to Run Power Automate with elevated rights. Power Automate allows you to handle Windows services via the available Windows services actions. With these actions, you can maintain complete control of the operating system and limit the running services. These actions allow desktop flows to start, stop, pause, and

Ações: 6

## If service

Marks the beginning of a conditional block of actions depending on whether a service is running, paused, stopped or installed on the computer.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| If service | N/A | Is stopped, Is installed, Isn't installed, Is running, Is paused | Is running | The state of the service to check |
| Service name | No | Text value |  | The name of the service to check |

Exceções: Service not found; Can't retrieve status for service

## Wait for service

Suspend the execution of the automation until a service is running, paused or stopped on the computer.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Wait for service to | N/A | Stop, Start, Pause | Start | Specifies whether the flow pauses until a certain service starts, stops or pauses |
| Service name | No | Text value |  | The name of the service to check |

Exceções: Service not found; Can't retrieve status for service

## Start service

Start a stopped Windows service.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Service to start | No | Text value |  | The name of the service to start |

Exceções: Service not found; Service is already running; Can't start service

## Stop service

Stop a running Windows service.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Service to stop | No | Text value |  | The name of the service to stop |

Exceções: Service not found; Service isn't running; Can't stop service

## Pause service

Pause a running Windows service.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Service to pause | No | Text value |  | The name of the service to pause |

Exceções: Service not found; Service isn't running; Can't pause service

## Resume service

Resume a paused Windows service.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Service to resume | No | Text value |  | The name of the service to resume |

Exceções: Service not found; Service isn't running; Can't resume service
