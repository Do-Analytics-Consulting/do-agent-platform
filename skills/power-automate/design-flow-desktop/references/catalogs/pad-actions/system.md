# System actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/system

>[!NOTE] >The System group of actions has been segregated into some new categories. To find more information about these categories, go to Workstation and Scripting actions references. Use the system actions to automate tasks fundamental to the Windows operating system. Launch any of your installed applications with the **Run application** action. You must enclose any command line arguments in double quotes and separate them by space. The following example opens a specific Word document in quiet mode. >[!NOTE] >The Application path field has to point to the executable of the application. You c

Ações: 8

## If process

Marks the beginning of a conditional block of actions depending on whether a process is running or not.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| If process | N/A | Is running, Isn't running | Is running | State of the process to check |
| Process name | No | Text value |  | The name of the process to check |
| From User | N/A | Boolean value | False | Determine whether the process runs under a specific user or not |
| User name | No | Text value |  | Specify the name of the user running the process. The format is either domain\username or username. |

Exceções: Can't retrieve list of processes

## Wait for process

Suspends the execution until a process starts or stops.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Process name | No | Text value |  | The name of the process to check |
| From User | N/A | Boolean value | False | Determine whether the process runs under a specific user or not |
| User name | No | Text value |  | Specify the name of the user running the process. The format is either domain\username or username. |
| Wait for process to | N/A | Start, Stop | Start | Whether to wait until a certain process starts or stops |
| Fail with timeout error | N/A | Boolean value | False | Specify whether you want the action to wait indefinitely or fail after a set time period |

Exceções: Can't retrieve list of processes; Timeout error

## Run application

Executes an application or opens a document by executing the associated application. > [!IMPORTANT] > Many applications with advanced functionality require elevated rights to prevent unauthorized access to system resources. To launch these applications using the **Run application** action, run Power Automate with administrator rights. To find more information regarding running Power Automate as an administrator, go toRun Power Automate with elevated rights.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Application path | No | File |  | The executable file as a complete file path |
| Command line arguments | Yes | Text value |  | Add extra arguments that would go after the executable file name. For example, enter notepad.exe in the application path and a specific text file in the command line arguments |
| Working folder | Yes | Folder |  | The full path of the folder to work out of, if applicable. |
| Window style | N/A | Normal, Hidden, Minimized, Maximized | Normal | Choose the appearance and size of the application window when it opens |
| After application launch | N/A | Continue immediately, Wait for application to load, Wait for application to com… | Continue immediately | Whether the next action executes immediately, or waits until the program loads or completes |
| Timeout | Yes | Numeric value | 0 | The maximum wait time, and how long before forcing a continue |

Produz: `AppProcessId` (Numeric value), `AppExitCode` (Numeric value), `WindowHandle` (Numeric value)

Exceções: File or application not found; Access denied for application or File; Can't retrieve application's main window handle; Can't execute application or open file

## Terminate process

Immediately stops a running process.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Specify process by | N/A | Process ID, Process name | Process name | Specify whether the process to terminate is specified by its name, or by its ID |
| Process ID | No | Numeric value |  | The ID of the process to terminate |
| Process name | No | Text value |  | The name of the process to terminate. If more than one process with the same name is running, all of them are terminated |
| From User | N/A | Boolean value | False | Determine whether the process runs under a specific user or not |
| User name | No | Text value |  | Specify the name of the user running the process. The format is either domain\username or username. |

Exceções: Process with specified ID not running; Failed to terminate process

## Ping

Sends a message to determine whether a remote computer is accessible over the network.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Host name | No | Text value |  | The name of the remote computer or an IP address |
| Timeout | Yes | Numeric value | 5000 | The maximum number of milliseconds to wait for the Ping reply message |

Produz: `PingResult` (Text value), `RoundTripTime` (Numeric value)

Exceções: Can't complete ping action

## Set Windows environment variable

Sets an environment variable to a given value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Environment variable name | No | Text value |  | The name of the environment variable |
| New environment variable value | No | Text value |  | The value that is set to the environment variable |
| Type | N/A | User, System | User | The type of the environment variable |

Exceções: Indicates a problem setting the environment variable's value; Insufficient permissions

## Get Windows environment variable

Retrieves the value of an environment variable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Environment variable name | No | Text value |  | The name of the environment variable whose value will be retrieved |
| Search for variable only in scope | N/A | Boolean value | False | Specify whether to search for the variable only in a specific scope |
| Scope | N/A | User, System | User | The scope from which the environment variable should be retrieved |

Produz: `EnvironmentVariableValue` (Text value)

Exceções: Environment variable doesn't exist; Insufficient permissions

## Delete Windows environment variable

Deletes an environment variable from a given scope.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Environment variable name | No | Text value |  | The name of the environment variable to delete |
| Type | N/A | User, System | User | The type of the environment variable to delete |

Exceções: Failed to delete environment variable; Insufficient permissions
