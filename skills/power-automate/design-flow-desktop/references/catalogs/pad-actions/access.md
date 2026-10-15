# Access actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/access

The Access automation feature lets you interact with locally stored Access databases. Start by creating an Access instance using the 'Launch Access' action. This instance serves as the input parameter for the rest of the actions, allowing you to perform actions on the desired Access database. The following actions are available: * Launch Access * Close Access * Read Access table * Run Access query * Run Access macro >[!NOTE] > Access actions in Power Automate for desktop are compatible with Microsoft Access 2013 or later versions.

Ações: 5

## Launch Access

Launches an Access database.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Database path | N/A | Path of database |  | The full path of the Access database to open. |
| User interaction mode | N/A | Boolean value | False | Specify if the Access instance allows user interaction. This mode keeps the application running after the flow closes and permits user interaction alongside automation but can cause popups and errors… |
| Make instance visible | N/A | Boolean value | True | Specify whether to make the Access window visible or hide it. |
| Database password | Yes | Direct encrypted input or Text value |  | The encryption password of the database, if it's password-protected |
| Exclusive | N/A | Boolean value | False | Specify whether to open the database in exclusive mode. When enabled, the database can't be shared with others while it's open. |

Produz: ``AccessInstance`` (Access instance)

Exceções: The Access database was not found; Failed to open existing Access database; Failed to launch Access; Access application is not installed

## Read Access table

Reads an Access table

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Access instance | N/A | Access instance |  | The Access instance to work with. This variable must be specified in a Launch Access action. |
| Table name | N/A | Text |  | The name of the Access table. You must type the exact name of the table as it is stored in the specific Access database. |

Produz: `Result` (Text)

Exceções: Failed to read an Access table

## Run Access query

Runs a stored Access query

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Access instance | N/A | Access instance |  | The Access instance to work with. This variable must be specified in a Launch Access action. |
| Query name | N/A | Text |  | The name of the stored Access query. You must type the exact name of the query as it is stored in the specific Access database. |
| Query type | N/A | Select query, Action query | Select query | Specify whether this query is a Select or Action query. |
| Contains parameter | Yes | Boolean | False | Specify the parameters required to run the query. Ensure the parameter names and data types match the ones in the query. |

Produz: `QueryResult` (Text), `AffectedRows` (Text)

Exceções: Failed to run an Access query

## Run Access macro

Runs a stored Access macro

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Access instance | N/A | Access instance |  | The Access instance to work with. This variable must be specified in a Launch Access action. |
| Macro name | N/A | Text |  | The name of the stored Access macro. You must type the exact name of the macro as it is stored in the specific Access database. |
| Is VBA Macro | No | Boolean | False | Specify if the macro is a VBA macro. |
| Contains parameter | Yes | Boolean | False | Specify the parameters required to run the macro. Ensure the parameter names and data types match the ones in the macro. |

Exceções: Failed to run an Access macro

## Close Access

Closes an Access instance

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Access instance | N/A | Access instance |  | The Access instance to work with. This variable must be specified in a Launch Access action. |
| Before closing Access | N/A | Do not save changes, Save changes | Do not save changes | Specify whether to save the Access database before closing this instance. |

Exceções: Failed to close Access
