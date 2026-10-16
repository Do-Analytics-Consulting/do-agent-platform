# SAP automation actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/sap

Our group of actions for SAP automation provides a set of tools to help streamline and automate your SAP workflows. With these actions, you can easily launch the SAP GUI app, create new sessions, select menu items, start and end transactions, and more. With the actions of the SAP automation group, you can easily interact with SAP UI elements by clicking on them, filling in text fields, and extracting their data. Just enter the SAP UI element ID attribute value. If you don't know the ID value, you can use the Power Automate for desktop UI element picker to capture the required SAP element and r

Ações: 11

## Launch SAP

Open the SAP GUI application and connect to an SAP system. For connection mode: - The server description option allows you to connect with an SAP system through the SAP name or IP address. To do this, you need the necessary login credentials and access permissions. The server description is a human-readable name or description of the SAP system. - The server connection string option allows you to connect with an SAP system through a connection string. The server connection string typically inclu

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Connection mode | N/A | Server description and server connection string | Server description | Specify how to connect to the SAP GUI server. |
| Login mode | N/A | Manual login and single sign-on (SSO) | Manual login | Specify how to log in to the SAP GUI server, either log in to the server by manually entering your username and password or using single sign-on (SSO). |
| Server description | Yes | Text value |  | Specifies SAP system name or IP address for connection. |
| Connection string | Yes | Text value |  | Specifies the connection string for the SAP GUI server. The connection string is a unique identifier that specifies the server's name, system number, and other connection details. |
| Client | No | Text value |  | Specifies the SAP client number for connection. |
| Username | No | Text value |  | Specifies the SAP user ID for login. |
| Password | Yes | Text value |  | Specifies the SAP user password for login. |
| Language | No | Text value |  | Specifies the SAP login language for the user interface. |
| Multiple logon options | No | Terminate this logon, continue this logon and end any other logons, Continue th… | Terminate this logon | Multiple logon options specify how the SAP system behaves when the user tries to log in when they're already logged in. |

Produz: ``SAPInstance`` (SAP instance), ``CurrentSAPLoginTerminated`` (Boolean value), ``OtherSAPLoginTerminated`` (Boolean value)

Exceções: SAP GUI login action fails

## Attach

Attach the running SAP GUI application to an SAP instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Attach mode | No | Foreground or last activated, Window title | Window title | Specifies the mode for attaching the SAP instance to a window. If Foreground or last activated option is selected, the SAP instance is attached to the SAP session in the foreground. If there's no SAP… |
| Window title | Yes | Text |  | Specifies the title of the SAP window to which the instance is attached. The window title can be selected from the drop-down list of existing SAP sessions or entered manually. |

Produz: ``SAPInstance`` (SAP instance)

Exceções: Attach to SAP error

## Create new SAP session

Creates a new SAP session based on the same SAP instance. > [!NOTE] > SAP GUI doesn't allow more than six active connections (sessions) to an SAP system.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |

Produz: ``SAPInstance`` (SAP instance)

Exceções: Create new SAP session action fails

## Select SAP navigation item

Select an SAP menu item in the application toolbar of the SAP window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. Define this variable in a previous SAP login action. |
| Navigation item name | No | Text value |  | The name of the item in the navigation toolbar to select, such as 'System'. You can also specify an option from a submenu by using the '>' symbol to indicate the parent-child relationship. For exampl… |

Exceções: SAP GUI select navigation toolbar item error

## Select SAP menu item

Select an SAP menu item in the window tool bar. Enter the name of the item in the respective input parameter manually, in the same language as the SAP GUI screen is being displayed.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |
| Menu item name | No | Text value |  | The name of the menu item in the toolbar to be selected, such as ‘Save’. Insert the name of the menu item as it's displayed in the machine’s SAP installation. |

Exceções: Select SAP menu item action fails

## Close SAP connection

Close the SAP connection of the selected SAP instance. Note that all instances related to the specific connection will be terminated.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |

Exceções: Close SAP session action fails

## Start SAP transaction

Opens a specific transaction code in existing session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |
| Transaction code | No | Text value |  | The transaction code that you desire to execute. |

Exceções: Start SAP transaction action fails

## End SAP transaction

Closes the SAP transaction in a specific SAP instance and returns to the SAP easy access menu. An SAP transaction must be started before for the specific SAP session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |

Exceções: End SAP transaction action fails

## Click SAP UI element

Interacts through click action on any UI element of an SAP window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |
| Element type | No | Basic SAP element, Checkbox, Label, Drop-down list, Grid element | Basic SAP element | Select the SAP element type you want to interact with. The ‘Click SAP element’ option performs a click action on any SAP element like buttons, radio buttons, tabs, text fields, or trees. |
| SAP element ID | No | Numeric |  | The SAP element’s ID. This parameter determines the UI element in SAP that action interacts with. You can use the below button for indication the SAP UI element in the SAP screen or insert the value … |
| SAP element ID | No | Numeric |  | The SAP element’s ID. This parameter determines the UI element in SAP that action interacts with. You can use the below button for indication the SAP UI element in the SAP screen or insert the value … |
| Set SAP checkbox state to | Yes | Checked, Unchecked | Checked | Specify whether the checkbox becomes checked or unchecked. |
| SAP label operation | Yes | Expand, Collapse, Choose | Expand | Specify whether to expand or collapse the SAP label. |
| Drop-down option value | Yes | Text value |  | Specify the drop-down option is selected. |
| SAP grid element | Yes | Cell, Row, Header, List, Button, Toolbar Button, Checkbox, Radio Button | Cell | Select the SAP grid element type you want to interact with. |

Exceções: Click Sap GUI Element error

## Get details of SAP UI element

Gets the value of an SAP UI element's attribute in an SAP window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |
| SAP element ID | No | Numeric |  | The SAP element’s ID. This parameter determines the UI element in SAP that action interacts with. You can use the below button for indication the SAP UI element in the SAP screen or insert the value … |
| Attribute name | No | Text value | Own text | The attribute whose value is retrieved. |

Produz: `AttributeValue` (Text value)

Exceções: Get SAP element detail error

## Populate SAP text field in element

Fills a text box in an SAP window with the specified text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| `SAPInstance` | No | SAP instance |  | Select the variable that holds the SAP instance you want to work with. This variable should be defined in a previous SAP login action. |
| SAP element ID | No | Numeric |  | The SAP element’s ID. This parameter determines the UI element in SAP that action interacts with. You can use the below button for indication the SAP UI element in the SAP screen or insert the value … |
| Text to fill in | No | Direct encrypted input or Text value |  | The text to fill in the SAP text field |
| If field isn't empty | Yes | Replace text, Append text | Replace text | Specify whether to replace existing content, or to append. |

Exceções: Populate Sap Text Field Value error
