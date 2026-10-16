# CMD session actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/cmd

Use the **Open CMD session** action to commence a command prompt session. Specify the working folder, and optionally change the code page in the **Advanced** section. All CMD session actions require the produced CMD session variable. To run a command, deploy the **Write to CMD session** action, specify a command, and select to send **Enter**. The following example creates a new folder in the current working directory. :::image type="content" source="media\cmd\write-to-cmd-example.png" alt-text="Screenshot of the Write to CMD session action."::: To ensure that a specific output appears on the c

Ações: 5

## Open CMD session

Open a new CMD session. > [!IMPORTANT] > To prevent unauthorized access, Windows require administrator rights to access protected folders. To use a protected folder as a working folder in the **Open CMD session** action, run Power Automate with administrator rights. To find more information regarding running Power Automate as an administrator, go to Run Power Automate with elevated rights.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Working folder | Yes | Folder |  | The full path of the folder to start the CMD session, if applicable |
| Change code page | N/A | Boolean value | False | Specifies whether to change the session's current code page |
| Encoding | No | ASMO-708 : Arabic (ASMO 708), big5 : Chinese Traditional (Big5), cp1025 : IBM E… | utf-8 : Unicode (UTF-8) | The encoding to use when reading the output |

Produz: `CmdSession` (CMD session)

Exceções: Can't start command session; Working directory doesn't exist

## Read from CMD session

Read the output of a CMD session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| CMD session | No | CMD session |  | A previously opened CMD session |
| Separate output from error | N/A | Boolean value | False | Specifies whether to store the standard output and the standard error into different variables or combined into one |

Produz: `CmdOutput` (Text value), `CmdError` (Text value)

Exceções: CMD session is closed

## Write to CMD session

Execute a command on an open CMD session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| CMD session | No | CMD session |  | A previously opened CMD session variable |
| Command | No | Text value |  | The name of the command to execute |
| Send **Enter** after command | N/A | Boolean value | True | Specifies whether to send an **Enter** the command |

Exceções: Can't write to CMD session; CMD session is closed

## Wait for text on CMD session

Wait for a specific text on a previously opened CMD session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| CMD session | No | CMD session |  | An open CMD session variable |
| Text to wait | No | Text value |  | The text or regular expression to wait to appear on standard output or on standard error |
| Is regular expression | N/A | Boolean value | False | Specifies whether to wait for a regular expression instead of plain text |
| Ignore case | N/A | Boolean value | True | Specifies whether the text to wait should match with standard output or standard error without taking into account the case of the text |
| Timeout | Yes | Numeric value | 0 | Specifies whether to wait indefinitely for the text to appear or to fail if the text doesn't show up within a set time period |

Exceções: CMD session is closed; Timeout occurred while waiting for text

## Close CMD session

Close a previously opened CMD session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| CMD session | No | CMD session |  | The CMD session to close. Specify this variable in an open CMD session action |
