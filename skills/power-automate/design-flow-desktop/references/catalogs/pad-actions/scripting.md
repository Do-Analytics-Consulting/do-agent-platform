# Scripting actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/scripting

> [!IMPORTANT] > To prevent unauthorized access, Windows require administrator rights to access protected resources. To access protected resources (such as files) using the scripting actions, run Power Automate with administrator rights. To find more information regarding running Power Automate as an administrator, go to Run Power Automate with elevated rights. Scripting actions enable you to run blocks of code and implement custom behavior in your desktop flows. > [!IMPORTANT] > As announced on October 2023, VBScript is deprecated from Windows. In future releases of Windows, VBScript will be

Ações: 8

## Natural language to script powered by Copilot (preview)

!INCLUDE [cc-beta-prerelease-disclaimer] Natural language to script is a new Copilot capability added in Power Automate for desktop. It lets you quickly generate the code used in the scripting actions by just describing it in natural language. This feature is available in the following scripting actions: - **Run PowerShell** - **Run VBScript** - **Run DOS command** - **Run Python** - **Run JavaScript** !INCLUDE [cc-preview-features-definition]

## Working with variables in scripting actions

To declare variables in scripting actions and return results in Power Automate, use the following commands: - To declare new variables in PowerShell scripts, use the **$** notation. To return values from Run PowerShell script actions to Power Automate, use the **Write-Output** command. ```PowerShell $variableName = "variableValue" Write-Output $variableName ``` - Python scripts don't require any special notation to declare new variables. To return values from Run Python script actions, use the *

## Run DOS command

Executes a DOS command or console application in invisible mode and retrieves its output upon completion.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| DOS command or application | No | File |  | The name of DOS command or a console application, with arguments if applicable |
| Working folder | Yes | Folder |  | The full path of the folder to work out of, if applicable |
| Fail after timeout | Yes | Boolean value |  | Specify whether the DOS command or application will run indefinitely or fail after a set period of time |
| Timeout | No | Numeric value | 10 | The maximum number of seconds to wait for the script to complete (-1 for indefinitely) |
| Change code page | N/A | Boolean value | False | Specifies whether to change the session's current code page |
| Encoding | No | ASMO-708: Arabic (ASMO 708), big5: Chinese Traditional (Big5), cp1025: IBM EBCD… | utf-8: Unicode (UTF-8) | The encoding to use when reading the output |

Produz: `CommandOutput` (Text value), `CommandErrorOutput` (Text value), `CommandExitCode` (Numeric value)

Exceções: Can't execute command or console application; Failed to run script in the allotted time

## Run VBScript

Executes some custom VBScript code and retrieves its output into a variable. You can use this action to include your own custom VBScript code in the desktop flow, while also having the ability to use variables therein, to generate dynamic VBScript content if needed.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| VBScript to run | Yes | Text value |  | The VBScript code to execute. Variables might be included within the script since they evaluate before the execution of the VBScript |
| Fail after timeout | Yes | Boolean value | N/A | Specify whether the VBScript script will run indefinitely or fail after a set period of time |
| Timeout | No | Numeric value | 10 | The maximum number of seconds to wait for the script to complete (-1 for indefinitely) |

Produz: `VBScriptOutput` (Text value), `ScriptError` (Text value)

Exceções: Failed to run script in the allotted time

## Run JavaScript

Executes some custom JavaScript code and retrieves its output into a variable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| JavaScript to run | Yes | Text value |  | The JavaScript code to execute. Variables might be included within the script since they evaluate before the JavaScript code's execution |
| Fail after timeout | Yes | Boolean value |  | Specify whether the JavaScript script will run indefinitely or fail after a set period of time |
| Timeout | No | Numeric value | 10 | The maximum number of seconds to wait for the script to complete (-1 for indefinitely) |

Produz: `JavascriptOutput` (Text value), `ScriptError` (Text value)

Exceções: Failed to run script in the allotted time

## Run PowerShell script

Executes some custom PowerShell script and retrieves its output into a variable. You can use this action to include your own custom PowerShell code in the desktop flow, while also having the ability to use variables therein, to generate dynamic PowerShell content if needed.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| PowerShell code to run | Yes | Text value |  | The PowerShell code to execute. Variables can be included within the script since they evaluate before the execution of the PowerShell code |
| Fail after timeout | Yes | Boolean value |  | Specify whether the PowerShell script will run indefinitely or fail after a set period of time |
| Timeout | No | Numeric value | 10 | The maximum number of seconds to wait for the script to complete (-1 for indefinitely) |

Produz: `PowershellOutput` (Text value), `ScriptError` (Text value)

Exceções: Failed to run PowerShell script; Failed to run script in the allotted time

## Run Python script

Executes Python script code and retrieves its output.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Python script to run | No | Text value |  | The Python script code to execute |
| Python version | No | Python 2.7, Python 3.4 | Python 2.7 | Specify which version of Python to use when executing the script |
| Module folder paths | Yes | List of Folders |  | The paths of folders where external Python modules lie |

Produz: `PythonScriptOutput` (Text value), `ScriptError` (Text value)

Exceções: Failed to run Python script; Directory not found

## Run .NET script

Executes .NET (C#/VB.NET) script code and retrieves its output.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Language | N/A | C#/ VB.NET | C# | The language of the script |
| .NET script imports | Yes | Text value |  | The .NET script imports to be included in the script |
| References to be loaded | Yes | Folder |  | The root path where .NET dynamic link libraries (.dll files) references are located |
| Script parameters | Yes | Script Parameters as defined by the user |  | Setting the values of the parameters that are defined in the script |
| .NET code to run | No | Text value |  | The .NET code to run |

Exceções: Failed to run the .NET script
