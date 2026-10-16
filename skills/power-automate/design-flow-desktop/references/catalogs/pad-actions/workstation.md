# Workstation actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/workstation

The workstation group of actions provides a collection of actions that automate some essential functionalities of your workstation. To print a document, deploy the **Print document** action and populate the path of the file you want to print. :::image type="content" source="media/workstation/print-document-action.png" alt-text="Screenshot of the Print document action."::: To change the default printer of the workstation, use the **Set default printer** action. To check which is the current default printer, use the **Get default printer** action. If you want to sign out of your Windows account,

Ações: 13

## Print document

Prints a document on the default printer.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Document to print | No | File |  | The path of the document to print |

Exceções: Document not found; Access denied for document; Can't print document

## Get default printer

Gets the name of the default printer.

Produz: `PrinterName` (Text value)

Exceções: Can't get default printer

## Set default printer

Sets a printer as the default printer.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Printer name | No | Text value |  | The name of the printer to set as default |

Exceções: Can't set default printer

## Show desktop

Shows the desktop.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Operation | N/A | Minimize all windows (show desktop), Restore all windows (undo show desktop) | Minimize all windows (show desktop) | Specify whether to minimize all windows to reveal the desktop or restore all windows to their original respective states |

## Lock workstation

Locks the workstation's display to protect it from unauthorized use.

Exceções: Can't lock the computer in non interactive mode; Can't lock the computer

## Play sound

Plays a system sound or a wav file.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Play sound from | N/A | System, WAV file | System | The type of sound to play |
| Sound to play | N/A | Asterisk, Beep, Exclamation, Hand, Question | Asterisk | The specific sound to play |
| File to play | No | File |  | The full path of the specific WAV file to play |

Exceções: Can't find sound file; Invalid sound file

## Empty recycle bin

Deletes all files from the windows recycle bin.

## Take screenshot

Takes a screenshot of the foreground window or the specified screen and saves the image in a file or to the clipboard.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Capture | N/A | All screens, Primary screen, Select screen, Foreground window | All screens | The area to capture |
| Screen to capture | No | Numeric value |  | Specify which screen to capture |
| Save screenshot to | N/A | Clipboard, File | Clipboard | The location to save the screenshot to |
| Image file | No | File |  | The full path of the file name where the captured image will be saved |
| Image format | N/A | BMP, EMF, EXIF, GIF, JPG, PNG, TIFF, WMF | BMP | The format for the image file to save |

Exceções: Failed to take screenshot; Failed to save screenshot to file; Failed to set screenshot to clipboard; Failed to get specified screen

## Control screen saver

Enables, disables, starts or stops the screensaver.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Screen saver action | N/A | Enable, Disable, Start, Stop | Enable | The function of the screensaver |

## Get screen resolution

Gets the width, height, bit count and frequency of a selected monitor.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Monitor number | No | Numeric value |  | The number of the monitor to get the resolution of |

Produz: `MonitorWidth` (Numeric value), `MonitorHeight` (Numeric value), `MonitorBitCount` (Numeric value), `MonitorFrequency` (Numeric value)

Exceções: Failed to get the screen's resolution

## Set screen resolution

Sets the width, height, bit count and frequency of a selected monitor during an attended desktop flow run. > [!IMPORTANT] > To use the **Set screen resolution** action in flows triggered through cloud flows, you must be connected to the console session of your machine, where you can manually change the screen resolution. For example, you can use your machine's physical screen to connect to the machine. In remote sessions, such as unattended scenarios that use remote desktop clients, the action h

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Monitor number | No | Numeric value |  | The number of monitor to set the resolution of |
| Monitor width | No | Numeric value |  | The value to set the monitor width to |
| Monitor height | No | Numeric value |  | The value to set the monitor height to |
| Monitor bit count | No | Numeric value |  | The value to set the monitor bit count to |
| Monitor frequency | No | Numeric value |  | The value to set the monitor frequency to |

Exceções: Failed to set the screen's resolution

## Log off user

Logs off the current user. >[!NOTE] > When you run the **Log off user** action through the flow designer, the action prompts you to verify that you want to log off the current user. However, the action doesn't require confirmation when the flow runs through the console or cloud flows. In all cases, the action will terminate the flow.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Force log off | N/A | Boolean value | False | Specify whether to force the user account to log off, regardless of unsaved files or programs that won't close |

Exceções: Can't log off user in non interactive mode; Can't log off the current user

## Shutdown computer

Instructs the computer to shut down. > [!IMPORTANT] > > - Although a desktop flow containing the **Shutdown computer** action is set to shut down the machine, some unrelated factors, such as other running Windows processes, may prevent it from achieving it. > - When you run the **Shutdown computer** action through the flow designer, the action prompts you to verify that you want to shut down the computer. However, the action doesn't require confirmation when the flow is run through the console o

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Action to perform | N/A | Shutdown, Restart, Suspend, Hibernate | Shutdown | Specify which shutdown option the computer will perform |
| Force | N/A | Boolean value | False | Specify whether to force the computer to shut down, regardless of unsaved files or programs that won't close |

Exceções: Can't shut down the computer
