# UI automation actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/uiautomation

> [!IMPORTANT] > To prevent unauthorized access, Power Automate needs to run with the same or higher privileges as the applications it automates. To use the UI automation actions (except for the **Use desktop** action) to interact with applications that run with elevated privileges, run Power Automate as administrator. To find more information regarding running Power Automate as an administrator, go to Run Power Automate with elevated rights. Power Automate provides various UI automation actions to enable users to interact with Windows and desktop applications. Some UI automation actions requi

Ações: 33

## Get details of window

Gets a property of a window such as its title or its source text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Window | No | UI element |  | The window to get details from |
| Window property | N/A | Get window title, Get window text, Get window location and size, Get process na… | Get window title | Choose which property of the window to extract |
| Bring to front | N/A | Boolean value | True | Specify whether the window containing the UI element will be brought to the front during execution. If this option is disabled, the action is executed in the background. Note that not all UI elements… |

Produz: `WindowProperty` (General value)

Exceções: Failed to retrieve property of window

## Get details of a UI element in window

Gets the value of a UI element's attribute in a window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The UI element to get details from |
| Attribute name | Yes | Text value | Own Text | The attribute whose value will be retrieved |
| Bring to front | N/A | Boolean value | True | Specify whether the window containing the UI element will be brought to the front during execution. If this option is disabled, the action is executed in the background. Note that not all UI elements… |

Produz: `AttributeValue` (Text value)

Exceções: Failed to retrieve attribute of UI element

## Get selected checkboxes in window

Retrieves the names of the selected checkboxes in a checkbox group or the state of a specific checkbox.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The checkbox or checkbox group |
| Operation | N/A | Get names of selected checkboxes in group, Get state of checkbox | Get names of selected checkboxes in group | Specify whether to retrieve the state of multiple selected checkboxes or just one |
| Bring to front | N/A | Boolean value | True | Specify whether the window containing the UI element should be brought to the front during execution. If this option is disabled, the action will be executed in the background. Note that not all UI e… |

Produz: `IsChecked` (Boolean value), `SelectedCheckboxes` (List of Text values)

Exceções: Failed to retrieve checkbox state(s)

## Get selected radio button in window

Retrieves the names of the selected radio button in a radio button group or the state of a specific radio button.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The radio button or radio button group |
| Operation | N/A | Get selected radio button name in group, Get state of radio button | Get selected radio button name in group | Specify whether to retrieve the name of the radio button that's selected inside a group of radio buttons or just the state of a single radio button |
| Bring to front | N/A | Boolean value | True | Specify whether the window containing the UI element will be brought to the front during execution. If this option is disabled, the action is executed in the background. Note that not all UI elements… |

Produz: `IsSelected` (Boolean value), `SelectedRadiobutton` (Text value)

Exceções: Failed to retrieve radio button state

## Extract data from window

Extracts data from specific parts of a window in the form of single values, lists, or tables.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Window | No | UI element |  | The window to extract data from |
| Store extracted data in | N/A | an Excel spreadsheet, A variable | an Excel spreadsheet | Specify where to store the extracted data |
| Bring to front | N/A | Boolean value | True | Specify whether the window containing the UI element will be brought to the front during execution. If this option is disabled, the action is executed in the background. Note that not all UI elements… |

Produz: `ExcelInstance` (Excel instance), `DataFromWindow` (General value)

Exceções: Extraction failed

## Extract data from table

Extracts data from a table in the form of a datatable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Table | No | UI element |  | The table or grid to extract data from |
| Store extracted data in | N/A | an Excel spreadsheet, A variable | an Excel spreadsheet | Specify where to store the extracted data |
| Bring to front | N/A | Boolean value | True | Specify whether the window containing the UI element is brought to the front during execution. If this option is disabled, the action is executed in the background. Not all UI elements are compatible… |

Produz: `ExcelInstance` (Excel instance), `DataFromTable` (General value)

Exceções: Extraction failed

## Take screenshot of UI element

Takes a screenshot of a UI element in window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The UI element in the window to capture as screenshot |
| Save mode | N/A | Clipboard, File | Clipboard | Specify whether to save the image into a file or store it into the clipboard |
| Image file path | No | File |  | Set the full path for the file to be saved |
| File format | N/A | BMP, EMF, EXIF, GIF, JPG, PNG, TIFF, WMF | BMP | The file format of the image file |

Produz: `ImageFile` (File)

Exceções: Failed to retrieve UI element; Failed to save image; Failed to take screenshot of UI element

## Focus text field in window

Sets the focus on a text box of a window and scrolls it into view.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text field | No | UI element |  | The text box to focus |

Exceções: Failed to set input focus in window text box

## Populate text field in window

Fills a text box in a window with the specified text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text box | No | UI element |  | The text box to populate |
| Text to fill in | No | Direct encrypted input or Text value |  | The text to fill in the text field |
| Simulate action | N/A | Boolean value | False | Simulate the keystrokes programmatically when populating text to UI text field elements. This option doesn't require the UI element's screen to be focused, it will not automatically bring it to the f… |
| If field isn't empty | Yes | Replace text, Append text | Replace text | Specify whether to replace existing content, or to append. |
| Click before populating | Yes | Left-click, Double-click, No | Left-click | Specify whether a left mouse click is performed before populating the text field or not. |

Exceções: Failed to write in textbox

## Press button in window

Presses a window button.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The button to press |

Exceções: Failed to press button

## Select radio button in window

Selects a radio button on a window. ##### Input parameters |Argument|Optional|Accepts|Default Value|Description| |-----|-----|-----|-----|-----| |Radio button|No|UI element||The radio button to select|

Exceções: Failed to select radio button UI element

## Set checkbox state in window

Checks or unchecks a checkbox in a window form.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Checkbox | No | UI element |  | The checkbox to set the state of |
| Set checkbox state to | N/A | Checked, Unchecked | Checked | Specify whether the checkbox will become checked or unchecked |

Exceções: Failed to set checkbox state

## Set drop-down list value in window

Sets or clears the selected options for a drop-down list in a window form.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Drop-down list | No | UI element |  | The drop-down list whose value to set |
| Operation | N/A | Clear selected options, Select options by name, Select options by index | Clear selected options | Specify whether you want to select a value by name or by ordinal position (1 2 3 ...) or clear the selected value of the drop-down list |
| Option names | No | List of Text values |  | Enter an option or a list of options to be selected in the drop-down list. Multiple options make sense only when working with multi-selection lists. If the list is single-selection, then only the fir… |
| Use regular expressions | N/A | Boolean value | False | Specify whether the option names values to interpret as a regular expression |
| Options indices | No | List of Numeric values |  | Enter an index or a list of indices to be selected in the drop-down list. Multiple options make sense only when working with multi-selection lists. If the list is single-selection, then only the firs… |

Exceções: Failed to select the specified options in the drop-down list

## Get window

Gets a running window, for automating desktop applications.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Get window | N/A | Specific window, Foreground window | Specific window | Specify whether to look using a selector or the foreground window |
| UI element | No | UI element |  | The selector of the window to get |
| Bring window to front | N/A | Boolean value | False | Specify whether to bring the window to the foreground automatically upon acquiring it |
| Fail if window isn't found | N/A | Boolean value | True | Specify whether to wait indefinitely for the window to appear or to fail if the window doesn't show up within a set time period |
| Timeout | No | Numeric value |  | The timeout to wait in seconds |

Produz: `WindowTitle` (Text value), `AutomationWindow` (Window instance)

Exceções: Failed to get window

## Focus window

Activates and brings to the foreground a specific window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window mode | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the window using a UI element or a combination of window title/class |
| Window | No | UI element |  | The window UI element |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window instance | No | Numeric value |  | The instance or handle of the window to focus |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to use. |

Exceções: Window wasn't found; Can't focus window; Can't perform window-related action in noninteractive mode

## Set window state

Restores, maximizes or minimizes a specific window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window mode | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the window using a UI element or a combination of window title/class |
| Window | No | UI element |  | The window UI element |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window instance | No | Numeric value |  | The instance or handle of the window to set the state of |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to use. |
| Window state | N/A | Restored, Maximized, Minimized | Restored | Choose in which state to display the window |

Exceções: Window wasn't found; Can't set window state; Can't perform window-related action in noninteractive mode

## Set window visibility

Shows a hidden window or hides a visible window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window mode | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the window using a UI element or a combination of window title/class |
| Window | No | UI element |  | The window UI element |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window instance | No | Numeric value |  | The instance or handle of the window to set the visibility of |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to use. |
| Visibility | N/A | Visible, Hidden | Hidden | Choose in which state to set the window visibility to |

Exceções: Window wasn't found; Can't set window visibility; Can't perform window-related action in noninteractive mode

## Move window

Sets the position of a specific window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window mode | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the Window using a UI element or a combination of window title/class |
| Window | No | UI element |  | The window UI element |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window instance | No | Numeric value |  | The instance or handle of the window to move |
| Window class | Yes | Text value |  | If you have two windows with the same title, Window Class might help differentiate between them. In this case, enter the class of the window to use. |
| Position X | No | Numeric value |  | The X position of the window |
| Position Y | No | Numeric value |  | The Y position of the window |

Exceções: Window wasn't found; Can't move window; Can't perform window-related action in noninteractive mode

## Resize window

Sets the size of a specific window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window mode | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the window using a UI element or a combination of window title/class |
| Window | No | UI element |  | The window UI element |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window instance | No | Numeric value |  | The instance or handle of the window to resize |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to use |
| Width | No | Numeric value |  | The new width, in pixels |
| Height | No | Numeric value |  | The new height, in pixels |

Exceções: Window wasn't found; Can't resize window; Can't perform window-related action in noninteractive mode

## Close window

Closes a specific window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window mode | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the window using a UI element or a combination of window title/class |
| Window | No | UI element |  | The window UI element |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window instance | No | Numeric value |  | The instance or handle of the window to close |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to use. |

Exceções: Window wasn't found; Can't close window; Can't perform window-related action in noninteractive mode

## If window contains

Marks the beginning of a conditional block of actions depending on whether a specific piece of text or UI element exists in a window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Check if window | N/A | Contains UI element, Doesn't contain UI element, Contains text, Doesn't contain… | Contains UI element | Check whether a specific text or UI element exists in a window |
| Check UI element state | N/A | Boolean value | False | Check whether a specific UI element is enabled or disabled |
| Text | No | Text value |  | The text to check for |
| UI element | No | UI element |  | The UI element to check for |
| Window | No | UI element |  | The window to check if the text exists on |
| State | N/A | Enabled, Disabled | Enabled | The UI element state to check for |

## Wait for window content

Suspends the execution of the automation until a specific piece of text or UI element appears or disappears from a Window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Wait until window | N/A | Contains UI element, Doesn't contain UI element, Contains text, Doesn't contain… | Contains UI element | Whether to wait for a specific text or UI element to appear in a window |
| Check UI element state | N/A | Boolean value | False | Check whether a specific UI element is enabled or disabled |
| Text | No | Text value |  | The text to check for |
| UI element | No | UI element |  | The UI element to check for |
| Window | No | UI element |  | The window to check if the text exists on |
| State | N/A | Enabled, Disabled | Enabled | The UI element state to check for |

Exceções: Wait for window content failed

## If image

This action marks the beginning of a conditional block of actions depending on whether a selected image is found on the screen or not.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| If image | N/A | exists, doesn't exist | exists | Whether to check for the existence or absence of the selected image |
| Image | No | List of Images |  | The image/s that the action will check if it/they exist |
| Search for image on | N/A | Entire screen, Foreground window only | Entire screen | Whether to look for the specified image in the foremost window only or the entire visible screen. Neither choice will find the image if it isn't clearly visible on the screen |
| Search mode | N/A | Search whole screen or foreground window, Search on specified subregion of scre… | Search whole screen or foreground window | Whether to scan the entire screen (or window) to find the supplied text or only a narrowed down subregion of it |
| Find all images in the list | N/A | Boolean value | False | Check whether all images on the list exist or don't exist |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion to scan for the supplied text |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion to scan for the supplied text |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion to scan for the supplied text |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion to scan for the supplied text |
| Tolerance | Yes | Numeric value | 10 | Specify how much the image(s) searched for can differ from the originally chosen image |
| Image matching algorithm | N/A | Basic, Advanced | Basic | Which image algorithm to use when searching for image |

Exceções: Can't check image in noninteractive mode; Invalid subregion coordinates

## Use desktop

Performs desktop and taskbar related operations.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The UI element to perform a click on |
| Click type | N/A | Left-click, Right-click, Double-click | Left-click | The kind of click to perform |
| Launch new application when left-clicking on the taskbar | N/A | Boolean value | True | When this parameter is set to 'true', it ensures that a new window of an application will be created when left-clicking on its icon in the 'quick launch' bar, also known as the taskbar of Windows 7 o… |

Exceções: Taskbar operation failed

## Select tab in window

Selects a tab from a group of tabs.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Tab | No | UI element |  | The tab to select |

Exceções: Selecting tab failed

## Wait for image

This action waits until a specific image appears on the screen or on the foreground window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Wait for image to | N/A | Appear, Disappear | Appear | Check whether to wait for the image(s) to appear or disappear |
| Image to wait for | No | List of Images |  | The image/s that the action will check if it/they exist |
| Search for image on | N/A | Entire screen, Foreground window only | Entire screen | Whether to look for the specified image in the foremost window only or the entire visible screen. Neither choice will find the image if it isn't clearly visible on the screen |
| Search mode | N/A | Search whole screen or foreground window, Search on specified subregion of scre… | Search whole screen or foreground window | Whether to scan the entire screen (or window) to find the supplied text or only a narrowed down subregion of it |
| Wait for all images | N/A | Boolean value | False | Whether to wait for all the images on the list to appear(disappear), or just one of them |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion to scan for the supplied text |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion to scan for the supplied text |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion to scan for the supplied text |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion to scan for the supplied text |
| Tolerance | Yes | Numeric value | 10 | Specify how much the image(s) searched for can differ from the originally chosen image |
| Image matching algorithm | N/A | Basic, Advanced | Basic | Which image algorithm to use when searching for image |
| Fail with timeout error | N/A | Boolean value | False | Specify whether you want the action to wait indefinitely or fail after a set time period |

Produz: `X` (Numeric value), `Y` (Numeric value)

Exceções: Wait for image failed; Can't check image in noninteractive mode; Invalid subregion coordinates

## Hover mouse over UI element in window

Hover the mouse over any UI element on window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | Select the UI element in window to hover |

Exceções: Failed to hover over element

## Click UI element in window

Clicks on any UI element of a window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The UI element to click on |
| Click type | N/A | Left-click, Right-click, Double-click, Middle-click, Left button down, Left but… | Left-click | The kind of click to perform |
| Simulate action | N/A | Boolean value | False | Specify whether to simulate the move of the mouse cursor over the element prior to clicking. This option does not require the UI element's screen to be focused, it will not automatically bring it to … |
| Mouse position relative to UI element | N/A | Top left, Top center, Top right, Middle left, Middle center, Middle right, Bott… | Middle center | Specify which section of the UI element the mouse will be moved to prior to clicking |
| Offset X | Yes | Text value | 0 | Offset the mouse from the position by this many pixels to the right |
| Offset Y | Yes | Text value | 0 | Offset the mouse from the position by this many pixels down |

Exceções: Click failed

## Select menu option in window

Selects an option in a menu of a window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The menu option to select |

Exceções: Failed to select option

## Drag and drop UI element in window

Drags and drops a UI element of a window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element to drag | No | UI element |  | The UI element to drag |
| UI element to drop over | No | UI element |  | The UI element to drop over |
| Click type | N/A | Left-click, Right-click | Left-click | Specify which mouse button to use for clicking and holding down, while dragging the UI element over to its destination |
| Mouse down offset X | Yes | Text value | 0 | Offset the mouse-down click, that will be used to grab the UI element drag, by this many pixels to the right |
| Mouse down offset Y | Yes | Text value | 0 | Offset the mouse-down click, that will be used to grab the UI element to drag, by this many pixels downwards |
| Mouse down position relative to drag-target UI element | N/A | Top left, Top center, Top right, Middle left, Middle center, Middle right, Bott… | Middle center | Specify which section of the UI element to drop the mouse onto prior to clicking |
| Mouse up offset X | Yes | Text value | 0 | Offset the mouse-up click, that will be used to grab the UI element to drag, by this many pixels to the right |
| Mouse up offset Y | Yes | Text value | 0 | Offset the mouse-up click, that will be used to grab the UI element to drag, by this many pixels downwards |
| Mouse up position relative to drop-target UI element | N/A | Top left, Top center, Top right, Middle left, Middle center, Middle right, Bott… | Middle center | Specify which section of the UI element to drag the mouse onto after clicking |

Exceções: UI element to drag wasn't found; Drop target UI element wasn't found; Drag and drop failed

## Expand/collapse tree node in window

Expands or collapses a node of a tree view residing in a window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| UI element | No | UI element |  | The tree node to expand/collapse |
| Folders path | Yes | Text value |  | A forward slash separated path made out of folder names leading to the tree node to expand or collapse |
| Use regular expressions | N/A | Boolean value | False | Specify whether each folder name in the path to interpret as a regular expression |
| Operation | N/A | Expand, Collapse | Expand | Specify whether to expand or collapse the tree node |

Exceções: Failed to set tree node to the specified state

## If window

This action marks the beginning of a conditional block of actions depending on whether a window is open or not or whether a window is the focused (foreground) window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Get window | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the Window using a UI element or a combination of window title/class |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window | No | UI element |  | The window UI element |
| Window instance | No | Numeric value |  | The instance or handle of the window to check |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to be used. |
| Check if window | N/A | Is open, Isn't open, Is focused, Isn't focused | Is open | The state of the window to be checked |

## Wait for window

Suspends the execution or the process until a specific window opens, closes, get or loses the focus.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Find window | N/A | By window UI element, By window instance/handle, By title and/or class | By window UI element | Specify whether to look for the window using a UI element or a combination of window title/class |
| Window title | Yes | Text value |  | The window title. Wildcards can be used, like '?' or '*'. |
| Window | No | UI element |  | The window UI element |
| Window instance | No | Numeric value |  | The instance or handle of the window to check |
| Window class | Yes | Text value |  | If there are two windows with the same title, window class might help differentiate between them. In this case, enter the class of the window to be used |
| Wait for window to | N/A | Open, Close, Become focused, Lose focus | Open | Whether to wait for a specific window to open, close, become focused (i.e become the foreground window), or lose focus (i.e stop being the foreground window). |
| Focus window after it opens | N/A | Boolean value | False | Bring the window to the front after it opens, so later actions are directed at this window |

Exceções: Can't focus window; Wait for window failed; Can't perform window-related action in noninteractive mode
