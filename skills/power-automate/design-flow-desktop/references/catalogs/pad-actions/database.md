# Database actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/database

To connect to a database, use the **Open SQL connection** action. A connection string specifies all information necessary to connect to a database, such as the driver, the database, server names, and the username and password. The following connection string connects to an Excel database: ```Connection string Provider=Microsoft.ACE.OLEDB.12.0;Data Source=C:\myFolder\myExcelFile.xlsx;Extended Properties="Excel 12.0 Xml;HDR=YES"; ``` The following connection string connects to an Access database: ```Connection string Provider=Microsoft.ACE.OLEDB.12.0;Data Source=C:\myFolder\myAccessFile.accdb; P

Ações: 5

## Configure a connection string manually

To manually build a connection string: 1. Select **Build connections string** to open the **Data Link Properties** dialog. The data link tool helps you compose the required connection string step by step. 2. Once you access the wizard, select the correct driver for the database under **Provider**. :::image type="content" source="media\database\data-link-properties-provider-tab.png" alt-text="Screenshot of the Data Link Properties tab."::: 3. Next, under the **Connection** tab, enter the remainin

## Open SQL connection

Open a new connection to a database.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Connection string | No | Text value |  | The connection string to use to connect to the database |

Produz: `SQLConnection` (SQL connection)

Exceções: Can't connect to data source; Invalid connection string

## Execute SQL statement

Connect to a database and execute a SQL statement. To execute an SQL query, use the **Execute SQL statement** action. Begin by providing a valid connection to the respective database. Select the desired option in the **Get connection by** property. You can either provide an **SQL connection variable** (you can create one by using the **Open SQL connection** action) or by providing the **Connection string**. Then input the SQL query you want to execute in the **SQL statement** property. You can a

## Natural language to script powered by copilot (preview)

!INCLUDE [cc-beta-prerelease-disclaimer] Natural language to script is a new copilot capability added in Power Automate for desktop. It lets you quickly generate scripts used in the execute SQL statement action by providing a description in natural language. > [!IMPORTANT] > !INCLUDE [cc-preview-features-definition]

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Get connection by | N/A | Connection string, [SQL connection variable] | SQL connection variable | Specifies whether to create a new connection from a given connection string or select an already open connection |
| SQL connection | No | SQL connection |  | The handle for the new SQL connection |
| Connection string | No | Text value |  | The connection string to use to connect to the database |
| SQL statement | No | Text value |  | The SQL statement to execute to the database |
| Timeout | Yes | Numeric value | 30 | The maximum amount of time to wait for a result from the database |

Produz: `QueryResult` (Datatable)

Exceções: Can't connect to data source; Invalid connection string; Error in SQL statement

## Close SQL connection

Close an open connection to a database.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| SQL connection | No | SQL connection |  | The handle for the new SQL connection |
