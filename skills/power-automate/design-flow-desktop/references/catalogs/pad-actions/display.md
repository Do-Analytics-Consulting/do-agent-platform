# Message boxes actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/display

You can use message boxes in your desktop flows to interact with users, request input, and provide an output. To display a message to the user while a flow runs, use the **Display message** action. You must specify the title of the message box, its content, the icon and the buttons in the box to be displayed. Moreover, you might set a default button to be preselected as well as to indicate if the message box should always be on top of all other windows on your machine and whether the message box is to be closed automatically after a certain amount of time. The example here displays a message b

Ações: 7

## Display message

Displays a message box.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Message box title | Yes | Text value |  | The text to use as the message box title |
| Message to display | Yes | Text value |  | The text to display as the actual message |
| Message box icon | N/A | None, Information, Question, Warning, Error | None | The icon to display with the message box |
| Message box buttons | N/A | OK, OK - Cancel, Yes - No, Yes - No - Cancel, Abort - Retry - Ignore, Retry - C… | OK | The buttons to display on the message box |
| Default button | N/A | First button, Second button, Third button | First button | The button to highlight by default. If the user presses **Enter**, this button will be pressed |
| Keep message box always on top | N/A | Boolean value | False | Specify whether the message box should always remain on top of all other windows |
| Close message box automatically | N/A | Boolean value | False | Specify whether the message box closes automatically after a preset time, as if the default button was pressed. Otherwise, the flow will wait until a button is pressed by the user |
| Timeout | Yes | Numeric value | 3 | The seconds to pause the automation while waiting for input, until continuing automatically |

Produz: `ButtonPressed` (Text value)

Exceções: Failed to display message box; Can't display message box in noninteractive mode

## Display input dialog

Displays a dialog box that prompts the user to enter text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Input dialog title | Yes | Text value |  | The dialog title |
| Input dialog message | Yes | Text value |  | The dialog message |
| Default value | Yes | Text value |  | Specify the text to display by default. If the user wishes to change this text, they can type over it. Otherwise, the default text will be used |
| Input type | N/A | Single line, Password, Multiline | Single line | The format for the input text. Choose Single line - password to hide the text or multiline so that a larger display box makes visible more than one line of text |
| Keep input dialog always on top | N/A | Boolean value | False | Specify whether the input dialog should always remain on top of all other windows |

Produz: `UserInput` (Text value), `ButtonPressed` (Text value)

Exceções: Failed to display input dialog; Can't display input dialog in non interactive mode

## Display select date dialog

Displays a dialog box that prompts the user to enter a date or date range.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Dialog title | Yes | Text value |  | The dialog title |
| Dialog message | Yes | Text value |  | The dialog message |
| Dialog type | N/A | Single date, Date range (two Dates) | Single date | Whether the user will enter a single date or two dates as the endpoints of a range of dates |
| Prompt for | N/A | Date only, Date and time | Date only | Specify whether the user will enter the date only or the date and time |
| Default value | Yes | Datetime |  | The default value for the date |
| Default value for second date | Yes | Datetime |  | The default value for the end date in a range |
| Keep date selection dialog always on top | N/A | Boolean value | False | Specify whether the date selection dialog should always remain on top of all other windows |

Produz: `SelectedDate` (Datetime), `SecondSelectedDate` (Datetime), `ButtonPressed` (Text value)

Exceções: Failed to display select date dialog; Can't display select date dialog in non interactive mode

## Display select from list dialog

Displays a dialog box with options that lets the user select from a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Dialog title | Yes | Text value |  | The dialog title |
| Dialog message | Yes | Text value |  | The dialog message |
| List to choose from | No | General value |  | The list to display as a drop-down menu for the user to choose from |
| Keep select dialog always on top | N/A | Boolean value | False | Specify whether the select dialog should always remain on top of all other windows |
| Limit to list | N/A | Boolean value | True | Whether to allow the user to enter their own answer outside of the list being displayed |
| Allow empty selection | N/A | Boolean value | False | Allow the user to not select anything, creating an empty selected item output |
| Allow multiple selections | N/A | Boolean value | False | Allow the user to select more than one choice. The selected item and selected index variables will hold a list of items |
| Preselect items starting with a + sign | N/A | Boolean value | False | Specify whether the items with a prepended '+' sign will appear automatically preselected |

Produz: `SelectedItem` (Text value), `SelectedItems` (List of Text values), `SelectedIndex` (Numeric value), `SelectedIndexes` (List of Numeric values), `ButtonPressed` (Text value)

Exceções: Failed to display select dialog; Can't display select dialog in noninteractive mode

## Display select file dialog

Displays the select file dialog and prompts the user to select one or more files.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Dialog title | Yes | Text value |  | The dialog title |
| Initial folder | Yes | Folder |  | The initial folder to open when browsing for a file. This folder is where the select file dialog action will start the user looking for the file(s) |
| File filter | Yes | Text value |  | A filter to limit the files retrieved. This parameter allows wild cards, for example "*.txt" or "document?.doc" (without the quotes). To allow the user to choose from multiple file filters, separate … |
| Keep file selection dialog always on top | N/A | Boolean value | False | Whether the file selection dialog should always remain on top of all other windows |
| Allow multiple selections | N/A | Boolean value | False | Whether the user will be able to select more than one file or not |
| Check if file exists | N/A | Boolean value | False | Whether only files that already exist will be accepted |

Produz: `SelectedFile` (File), `SelectedFiles` (List of Files), `ButtonPressed` (Text value)

Exceções: Failed to display select file dialog; Can't display select file dialog in noninteractive mode

## Display select folder dialog

Displays the select folder dialog and prompts the user to select a folder.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Dialog description | Yes | Text value |  | The description of the select folder dialog For example, "Please select the folder into which you wish to copy the files" |
| Initial folder | Yes | Folder |  | The initial folder to open. This folder will be the default folder unless the user picks a new one |
| Keep folder selection dialog always on top | N/A | Boolean value | False | Whether the folder selection dialog should always remain on top of all other windows |

Produz: `SelectedFolder` (Folder), `ButtonPressed` (Text value)

Exceções: Failed to display select folder dialog; Can't display select folder dialog in noninteractive mode

## Display custom form

Display a customized form that can include multiple types of elements, like text, number or file inputs etc.

Produz: `CustomFormData` (Custom object), `ButtonPressed` (Text value)

Exceções: Failed to display custom form
