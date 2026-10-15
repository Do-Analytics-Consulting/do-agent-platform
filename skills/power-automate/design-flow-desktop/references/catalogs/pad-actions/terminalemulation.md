# Terminal emulation actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/terminalemulation

Power Automate provides integration with terminal emulators through the **Terminal emulation** actions. These actions enable you to handle terminals and mainframes, and perform operations such as moving the cursor, setting and getting text, and sending keys. Before deploying any terminal actions, use the **Open terminal session** action to open a new connection with the installed provider. > [!IMPORTANT] > Before trying to connect to a terminal session, make sure that the actual terminal session is already open on your machine. If you've installed Micro Focus Reflection on your machine, choose

Ações: 8

## Open terminal session

Open a new terminal session. > [!NOTE] > Learn more about configuring the action in How to configure the open terminal session action.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Provider | N/A | Micro focus reflection, HLLAPI | Micro focus reflection | The terminal emulation to use |
| HLLAPI DLL path | No | File |  | The HLLAPI DLL of the provider. RocketSoftware BlueZone default name: 'ehlapi64.dll'. IBM Personal Communications default name: 'EHLAPI32.dll'. MicroFocus Rumba default path: 'System/ehlapi32.Dll'. C… |
| Installation path | No | Folder |  | The installation path of the provider's application on the user's file system |
| Configuration | N/A | Existing profile, Specify connection | Existing profile | Choose 'Existing profile' to select a file containing a preconfigured terminal emulation connection. Choose 'Specify connection' to specify the type of the connection, the host address and the port. |
| Session name | No | Text value |  | The session name to connect to. The HLLAPI short name, and it's a unique identifier for the host session. It can be found in the Terminal emulator's configuration settings. |
| Host type | N/A | IBM 3270, IBM 5250 | IBM 3270 | The host type of the connection |
| Profile | No | File |  | The file that contains the preconfigured connection |
| Host address | No | Text value |  | The host's address to connect to |
| Port | No | Numeric value |  | The port to be used for this connection |
| Attach to running session | N/A | Boolean value | False | Specifies whether to attach to a currently open/running terminal session |

Produz: `TerminalSession` (Terminal session)

Exceções: Error communicating with the emulator; Profile error

## Close terminal session

Close an open terminal session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session to close | No | Terminal session |  | The previously opened terminal session |

Exceções: Error communicating with the emulator

## Move cursor on terminal session

Move the terminal's cursor on the specified position.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session | No | Terminal session |  | The terminal session to work with |
| Row | No | Numeric value |  | The vertical position of the cursor on the screen |
| Column | No | Numeric value |  | The horizontal position of the cursor on the screen |

Exceções: Screen position out of bounds; Position commands aren't supported by the emulator; Operation is unavailable for this session type; Error communicating with the emulator

## Get text from terminal session

Get text from a terminal session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session | No | Terminal session |  | The terminal session to work with |
| Get text from | N/A | Field, Entire screen, Cursor position, Specific position | Field | The location to get the text from |
| Get field by | N/A | Label, Index, Position | Label | Specifies how to look for the field |
| Label | No | Text value |  | The label of the field to look for |
| Index | No | Numeric value |  | The index of the field to look for |
| Text length | No | Numeric value |  | The length of the text to receive |
| Row | No | Numeric value |  | The vertical position of the field on the screen |
| Column | No | Numeric value |  | The horizontal position of the field on the screen |

Produz: `TerminalText` (Text value)

Exceções: Error communicating with the emulator; Field index out of bounds; Field label not found; Screen position out of bounds; No field found at the given position; Terminal screen is unformatted; Position commands aren't supported by the emulator; Operation is unavailable for this session type

## Set text on terminal session

Set text on a terminal session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session | No | Terminal session |  | The terminal session to work with |
| Text | No | Direct encrypted input or Text value |  | The text to set on the specified location |
| Set text | N/A | Cursor position, Field | Field | The location to set the text to |
| Get field by | N/A | Label, Index, Position | Label | Specifies the way by which to look for the field |
| Label | No | Text value |  | The label of the field to look for |
| Index | No | Numeric value |  | The index of the field on the screen |
| Row | No | Numeric value |  | The vertical position of the field on the screen |
| Column | No | Numeric value |  | The horizontal position of the field on the screen |
| Treat @ character as literal | N/A | Boolean value | False | Check this box to send the '@' character literally. Leave this option disabled to sent it as a special character |

Exceções: Error communicating with the emulator; Field index out of bounds; Field label not found; Screen position out of bounds; No field found at the given position; Terminal screen is unformatted; Position commands aren't supported by the emulator; Operation is unavailable for this session type; Input text was rejected

## Send key to terminal session

Send a control key to a terminal session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session | No | Terminal session |  | The terminal session to work with |
| Control key | N/A | Transmit, Alt cursor, Attention, Backspace, Back tab, Block toggle, Break, Canc… | Transmit | The key to submit to the session |

Exceções: Error communicating with the emulator; Key not supported

## Wait for text on terminal session

Wait for a specific text to appear on a terminal session.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session | No | Terminal session |  | The previously opened terminal session |
| Text to wait for | No | Text value |  | The text or regular expression to wait to appear on the terminal screen or on a specified field |
| Regular expression | N/A | Boolean value | False | Specifies whether to wait for a regular expression instead of plain text |
| Wait for text location | N/A | Screen, Field | Screen | The location to wait for the text to appear on |
| Get field by | N/A | Label, Index, Position | Label | Specifies the way by which to look for the field |
| Label | No | Text value |  | The label of the field to look for |
| Index | No | Numeric value |  | The index of the field to look for |
| Row | No | Numeric value |  | The vertical position of the field on the screen |
| Column | No | Numeric value |  | The horizontal position of the field on the screen |
| Timeout | Yes | Numeric value | 0 | The maximum amount of time to wait |

Exceções: Error communicating with the emulator; Field index out of bounds; Field label not found; Screen position out of bounds; No field found at the given position; Terminal screen is unformatted; Position commands aren't supported by the emulator; Operation is unavailable for this session type; Timeout expired

## Search for text on terminal session

Search for all occurrences of a specific text on a terminal session

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Terminal session | No | Terminal session |  | The previously opened terminal session |
| Text to search for | No | Text value |  | The text or regular expression to search for on the terminal screen |
| Regular expression | N/A | Boolean value | False | Specifies whether to search for a regular expression instead of plain text |
| Column size | No | Numeric value | 80 | The number of the columns on the terminal screen |

Produz: `FindResults` (Datatable)

Exceções: Error communicating with the emulator; Text not found; Invalid regex expression
