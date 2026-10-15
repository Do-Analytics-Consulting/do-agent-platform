# Browser automation actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/webautomation

Browser automation actions enable you to interact with web applications and components through UI elements. Web UI elements, also called web elements, uniquely describe the web components that the action handles. To perform web automation, first create a new browser instance by using one of the **Launch Browser** actions. These actions support Microsoft Edge, Google Chrome, Mozilla Firefox, and Internet Explorer. For web automation to function correctly, you must have either the appropriate browser extension or a compatible WebDriver installed, depending on the interaction method you select. Y

Ações: 25

## WebDriver-based browser automation

Power Automate for desktop now supports web automation by using *WebDriver* as a method of interacting with a web browser. This new capability provides an alternative to the existing browser extension method for automating web applications. Each **Launch Browser** action includes a new drop-down menu labeled **Browser interaction method**, where you can choose between: - Browser extension (default) - WebDriver When you select WebDriver, make sure that you set up the corresponding WebDriver execu

## Adding UI elements

To add a new UI element, select **Add UI element** through the deployed browser automation action or the UI elements pane of the flow designer. :::image type="content" source="media/webautomation/create-ui-element.png" alt-text="Screenshot of the options to create a new UI element."::: All web-related UI elements are specified by one or more CSS selectors - web selectors - that pinpoint the hierarchical structure of the component on the page. Selectors use the **>** notation to indicate that eac

## Extract data from web page

Extract data from specific parts of a web page as single values, lists, rows, or tables. For more information about how to use this action, see Web data extraction.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the UI element on the web page to extract data from. |
| Extraction parameters | No | Datatable |  | The parameters to use when extracting data. Depending on the extraction mode, this parameter accepts different data. |
| Max web pages to process | No | Numeric value |  | This is the maximum number of web pages to process. |
| Send physical click for next page | N/A | Boolean value | False | Specify whether to physically move the mouse cursor over the page prior to clicking. A physical click is required for cases where emulated clicks to the page don't perform the intentional action on t… |
| Page CSS selector | No | Text value |  | This is the page CSS selector. |
| Extraction mode | N/A | <ul><li>Undefined</li><li>Single value</li><li>Handpicked values</li><li>List</… | Single value | Specify what to extract from the web page. |
| Use paging | N/A | Boolean value | False | Specify whether to use paging. |
| Get all web pages | N/A | Boolean value | False | Specify whether to get all web pages. |
| Process data upon extraction | N/A | Boolean value | False | Specify whether to process extracted data to present them exactly as displayed in the webpage. Processing of extracted data includes displaying of the information nested in iframes and filtering thro… |
| Timeout | Yes | Numeric value | 60 | Set the time in seconds that you want to wait for the extraction to complete before the action fails. |
| Store data mode | N/A | <ul><li>Variable</li><li>Excel spreadsheet</li></ul> | Variable | Specify whether to store the extracted data in a variable or an Excel spreadsheet. |

Produz: ``ExcelInstance`` (Excel instance), ``DataFromWebPage`` (Datatable)

Exceções: Failed to extract data.; Failed to launch Excel instance.; Failed to write values to Excel.

## Get details of web page

Get a property of a web page, such as its title or its source text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| Get | N/A | <ul><li>Web page description</li><li>Web page meta keywords</li><li>Web page ti… | Web page description | Select the information to retrieve from the web page. |

Produz: ``WebPageProperty`` (Text value)

Exceções: Failed to get details of web page.

## Get details of element on web page

Get the value of an element's attribute on a web page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the UI element on the web page to get details from. |
| Attribute name | No | Text value | Own Text | Enter or select the attribute whose value to retrieve. |

Produz: ``AttributeValue`` (Text value)

Exceções: Failed to retrieve attribute of UI element on web page.

## Take screenshot of web page

Takes a screenshot of the web page (or an element of the web page) currently displayed in the browser and saves the image to a file or the clipboard.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| Capture | N/A | <ul><li>Entire web page</li><li>Specific element</li></ul> | Entire web page | Specify whether to capture the entire web page or only a specific element of it. |
| UI element | No | UI element |  | Select the UI element on the web page to capture. |
| Save mode | N/A | <ul><li>Clipboard</li><li>File</li></ul> | Clipboard | Specify whether to save the image into a file or store it into the clipboard. |
| Image file | No | File |  | Set the full path for the file to save the image capture. |
| File format | N/A | <ul><li>BMP</li><li>EMF</li><li>EXIF</li><li>GIF</li><li>JPG</li><li>PNG</li><l… | BMP | Select the format of the image file. |

Exceções: Element with specified CSS selector not found.; Failed to save file.; Failed to save in the clipboard.; Failed to take screenshot.

## Focus text field on web page

Set the focus on an input element of a web page and scroll it into view.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the UI element on the web page to focus. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely before proceeding. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found.; Failed to set input focus on web page text field.

## Populate text field on web page

Fill a text field in a web page with the specified text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the text field to populate. |
| Text | No | <ul><li>Direct encrypted input</li><li>Text value</li></ul> |  | Enter the text to fill in the text field. |
| If field isn't empty | Yes | <ul><li>Replace text</li><li>Append text</li></ul> | Replace text | Specify whether to replace existing content, or to append. |
| Populate text using physical keystrokes | N/A | Boolean value | False | Emulate using physical keystrokes when populating text to UI text field elements. Physical keystrokes are required for cases that emulated text population doesn't perform the intentional action on th… |
| Emulate typing | N/A | Boolean value | True | Specify whether to fill the text field at once by setting the value of the text box, or emulate a user typing by sending characters one by one. The latter method is slower, but required in some compl… |
| Unfocus text box after filling it | N/A | Boolean value | False | Choose whether to unfocus the text box right after this action fills it with the specified text. If scraping autocompletion lists, set this parameter to **False**. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely after populating the text field. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears after populating the text field. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found.; Failed to write on text field.

## Set check box state on web page

Check or uncheck a check box in a web form.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the check box to set the *state of*. |
| Check box state | N/A | <ul><li>Checked</li><li>Unchecked</li></ul> | Checked | Select the check box *state*. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely after setting the check box state. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears after setting the check box state. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found.; Failed to set the state of the checkbox.

## Select radio button on web page

Select a radio button on the web page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | The radio button to select. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely after selecting the radio button. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears after selecting the radio button. |
| Dialog button to press | Yes | Text value | OK | The dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found; Failed to select radio button

## Set drop-down list value on web page

Set or clear the selected options for a drop-down list in a web form.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the drop-down list to set its value. |
| Operation | N/A | <ul><li>Clear all options</li><li>Select options by name</li><li>Select options… | Clear all options | Select whether to select a value or clear the selected value of the drop-down list. |
| Option names | No | List of Text values |  | Enter an option or a list of options to be selected in the drop-down list. Multiple options make sense only when working with multi-selection lists. If the list is single-selection, then only the fir… |
| Use regular expressions | N/A | Boolean value | False | Specify whether the option names values to interpret as a regular expression. |
| Option indices | No | List of Numeric values |  | Enter an index or a list of indices to be selected in the drop-down list. Multiple options make sense only when working with multi-selection lists. If the list is single-selection, then only the firs… |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely after setting the drop-down list value. |
| Timeout for webpage load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears after setting the drop-down list value. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found.; Failed to set the selected option.

## Press button on web page

Press a web page button.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the button to press. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely after pressing the button. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears after pressing the button. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found.; Failed to click on web page button.

## If web page contains

Mark the beginning of a conditional block of actions, depending on whether a specific piece of text or element exists in a web page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| Check if web page | N/A | <ul><li>Contains element</li><li>Doesn't contain element</li><li>Contains text<… | Contains element | Check whether a specific text or web page element exists in a web page. |
| UI element | No | UI element |  | Select the UI element on web page to check for. |
| Text | No | Text value |  | Enter the text on web page to check for. |

Exceções: Failed to communicate with the browser.

## Wait for web page content

Suspend the flow until a specific piece of text or web page element appears or disappears from a web page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| Wait for web page to | N/A | <ul><li>Contain element</li><li>Not contain element</li><li>Contain text</li><l… | Contain element | Specify whether to wait for a specific text or web page element to appear or disappear in a web page. |
| UI element | No | UI element |  | Select the UI element on web page to check for. |
| Text | No | Text value |  | Enter the text on web page to check for. |

Exceções: Wait for web page content failed.

## Launch new Internet Explorer

Launch a new instance or attach to a running instance of Internet Explorer for automating websites and web applications.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Launch mode | N/A | <ul><li>Launch automation browser</li><li>Launch new Internet Explorer</li><li>… | Launch automation browser | Specify whether to launch the automation browser, a new instance of Internet Explorer, or attach to an existing one. |
| Attach to Internet Explorer tab | N/A | <ul><li>By title</li><li>By URL</li><li>Use foreground window</li></ul> | By title | Specify whether to attach to an Internet Explorer tab by its title, URL, or attach to the active tab of Internet Explorer running as the foreground window. |
| Initial URL | No | Text value |  | Enter the URL of the website to visit when the web browser launches. |
| Tab title | No | Text value |  | Enter the title (or part of it) of the Internet Explorer tab to attach to. |
| Tab URL | No | Text value |  | Enter the URL (or part of it) of the Internet Explorer tab to attach to. |
| Window state | N/A | <ul><li>Normal</li><li>Maximized</li><li>Minimized</li></ul> | Normal | Specify whether to launch the browser window in normal, minimized, or maximized state. |
| Target desktop | N/A | <ul><li>Local computer</li><li>Any virtual desktop that is either currently con… | Local computer | Set the connection string of the target desktop that the browser launches. |
| Clear cache | N/A | Boolean value | False | Specify whether to clear the entire cache of the web browser right after launching it. |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all stored cookies in the web browser right after launching it. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely before proceeding. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | Close it, Press a button, Do nothing | Do nothing | Specify what to do if a pop-up dialog appears while loading the initial web page. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |
| Custom user agent string | Yes | Text value |  | Specify the custom user agent string for the runtime web helper. If this field remains empty, the runtime web helper uses by default the user agent string of Internet Explorer installed on the machin… |

Produz: ``InternetExplorer`` (Web browser instance)

Exceções: Failed to launch Internet Explorer.; Invalid URL

## Launch new Firefox

Launch a new instance or attach to a running instance of Firefox for automating websites and web applications. > [!NOTE] > When you set the **Launch mode** parameter to **Attach to running instance** and specify a URL to attach to, Power Automate for desktop first tries to find an exact URL match for half the configured timeout. If it can't find an exact match, it switches to a partial match for the remaining time. For example, with a 30-second timeout and target URL `www.microsoft.com`, Power A

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Launch mode | N/A | <ul><li>Launch new Instance </li><li> Attach to running instance</li></ul> | Launch new Instance | Specify whether to launch a new instance of Firefox or attach to an existing one. |
| Attach to Firefox tab | N/A | <ul><li>By title</li><li>By URL</li><li>Use foreground window</li></ul> | By title | Specify whether to attach to a Firefox tab by its title, URL, or attach to the active tab of Firefox running as the foreground window |
| Initial URL | No | Text value |  | Enter the URL of the website to visit when the web browser launches. |
| Tab title | No | Text value |  | Enter the title (or part of it) of the Firefox tab to attach to |
| Tab URL | No | Text value |  | Enter the URL (or part of it) of the Firefox tab to attach to |
| Window state | N/A | <ul><li>Normal</li><li>Maximized</li><li>Minimized</li></ul> | Normal | Specify whether to launch the browser window in normal, minimized, or maximized state. |
| Target desktop | N/A | <ul><li>Local computer</li><li>Any virtual desktop that is either currently con… | Local computer | Set the connection string of the target desktop that the browser launches. |
| Browser interaction method | N/A | <ul><li>Browser extension</li><li>WebDriver</li></ul> | Browser extension | Set how Power Automate for desktop communicates with the browser during web automation |
| Clear cache | N/A | Boolean value | False | Specify whether to clear the entire cache of the web browser right after launching it. |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all stored cookies in the web browser right after launching it. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely before proceeding. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears while loading the initial web page. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |
| Timeout | No | Numeric value | 60 | Set the time in seconds that you want to wait for the browser to be launched before the action fails |
| User data folder | N/A | <ul><li>Picture-in-Picture default</li><li>Browser default</li><li>Custom</li><… | Picture-in-Picture default | Specify the user data folder the browser uses when the flow runs in Picture-in-Picture. If Browser default is selected, the browser can't be opened on both the desktop and in Picture-in-Picture at th… |
| User data folder path | No | Folder |  | Specify the path of the user data folder the browser uses when the flow runs in Picture-in-Picture. Learn more |

Produz: `Browser` (Web browser instance)

Exceções: Failed to launch Firefox.; Invalid URL

## Launch new Chrome

Launch a new instance or attach to a running instance of Chrome for automating websites and web applications. > [!NOTE] > When you set the **Launch mode** parameter to **Attach to running instance** and specify a URL to attach to, Power Automate for desktop first tries to find an exact URL match for half the configured timeout. If it can't find an exact match, it switches to a partial match for the remaining time. For example, with a 30-second timeout and target URL `www.microsoft.com`, Power Au

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Launch mode | N/A | <ul><li>Launch new Instance</li><li>Attach to running instance</li></ul> | Launch new Instance | Specify whether to launch a new instance of Chrome or attach to an existing one |
| Attach to Chrome tab | N/A | <ul><li>By title</li><li>By URL</li><li>Use foreground window</li></ul> | By title | Specify whether to attach to a Chrome tab by its title, URL, or attach to the active tab of Chrome running as the foreground window |
| Initial URL | No | Text value |  | Enter the URL of the website to visit when the web browser launches. |
| Tab title | No | Text value |  | Enter the title (or part of it) of the Chrome tab to attach to |
| Tab URL | No | Text value |  | Enter the URL (or part of it) of the Chrome tab to attach to |
| Window state | N/A | <ul><li>Normal</li><li>Maximized</li><li>Minimized</li></ul> | Normal | Specify whether to launch the browser window in normal, minimized, or maximized state. |
| Target desktop | N/A | <ul><li>Local computer</li><li>Any virtual desktop that is either currently con… | Local computer | Set the connection string of the target desktop that the browser launches. |
| Browser interaction method | N/A | <ul><li>Browser extension</li><li>WebDriver</li></ul> | Browser extension | Set how Power Automate for desktop communicates with the browser during web automation |
| Clear cache | N/A | Boolean value | False | Specify whether to clear the entire cache of the web browser right after launching it. |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all stored cookies in the web browser right after launching it. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely before proceeding. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears while loading the initial web page. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |
| Timeout | No | Numeric value | 60 | Set the time in seconds that you want to wait for the browser to be opened before the action fails |
| User data folder | N/A | <ul><li>Picture-in-Picture default</li><li>Browser default</li><li>Custom</li><… | Picture-in-Picture default | Specify the user data folder the browser uses when the flow runs in Picture-in-Picture. If Browser default is selected, the browser can't be opened on both the desktop and in Picture-in-Picture at th… |
| User data folder path | No | Folder |  | Specify the path of the user data folder the browser uses when the flow runs in Picture-in-Picture. Learn more |

Produz: `Browser` (Web browser instance)

Exceções: Failed to launch Chrome; Invalid URL

## Launch new Microsoft Edge

Launch a new instance or attach to a running instance of Microsoft Edge for automating websites and web applications. > [!NOTE] > When you set the **Launch mode** parameter to **Attach to running instance** and specify a URL to attach to, Power Automate for desktop first tries to find an exact URL match for half the configured timeout. If it can't find an exact match, it switches to a partial match for the remaining time. For example, with a 30-second timeout and target URL `www.microsoft.com`,

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Launch mode | N/A | <ul><li>Launch new Instance</li><li>Attach to running instance</li></ul> | Launch new Instance | Specify whether to launch a new instance of Microsoft Edge or attach to an existing one |
| Attach to Microsoft Edge tab | N/A | <ul><li>By title</li><li>By URL</li><li>Use foreground window</li></ul> | By title | Specify whether to attach to a Microsoft Edge tab by its title, URL, or attach to the active tab of Microsoft Edge running as the foreground window |
| Initial URL | No | Text value |  | Enter the URL of the website to visit when the web browser launches. |
| Tab title | No | Text value |  | Enter the title (or part of it) of the Microsoft Edge tab to attach to |
| Tab URL | No | Text value |  | Enter the URL (or part of it) of the Microsoft Edge tab to attach to |
| Window state | N/A | <ul><li>Normal</li><li>Maximized</li><li>Minimized</li></ul> | Normal | Specify whether to launch the browser window in normal, minimized, or maximized state. |
| Target desktop | N/A | <ul><li>Local computer</li><li>Any virtual desktop that is either currently con… | Local computer | Set the connection string of the target desktop that the browser launches. |
| Browser interaction method | N/A | <ul><li>Browser extension</li><li>WebDriver</li></ul> | Browser extension | Set how Power Automate for desktop communicates with the browser during web automation |
| Clear cache | N/A | Boolean value | False | Specify whether to clear the entire cache of the web browser right after launching it. |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all stored cookies in the web browser right after launching it. |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely before proceeding. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears while loading the initial web page. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |
| Timeout | No | Numeric value | 60 | Set the time in seconds that you want to wait for the browser to be launched before the action fails |
| User data folder | N/A | <ul><li>Picture-in-Picture default</li><li>Browser default</li><li>Custom</li><… | Picture-in-Picture default | Specify the user data folder the browser uses when the flow runs in Picture-in-Picture. If Browser default is selected, the browser can't be opened on both the desktop and in Picture-in-Picture at th… |
| User data folder path | No | Folder |  | Specify the path of the user data folder the browser uses when the flow runs in Picture-in-Picture. Learn more |

Produz: `Browser` (Web browser instance)

Exceções: Failed to launch Microsoft Edge.; Invalid URL

## Create new tab

Create a new tab and go to the given URL (supported in Microsoft Edge, Chrome, and Firefox).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with |
| URL to go to | No | Text value |  | Enter the URL, or a variable containing the URL, to go to |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely before proceeding. |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears while loading the web page |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Produz: ``NewBrowser`` (Web browser instance)

Exceções: Invalid URL; Failed to create a new tab.

## Go to web page

Navigate the web browser to a new page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with |
| Navigate | N/A | <ul><li>To URL</li><li>Back</li><li>Forward</li><li>Reload web page</li></ul> | To URL | Specify where to navigate to |
| URL | No | Text value |  | Enter the URL to navigate to |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the web page to load completely before proceeding |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears while loading the web page |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Failed to navigate to web page.; Invalid URL

## Click link on web page

Click on a link or any other element of a web page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the UI element on web page to click. |
| Click type | N/A | <ul><li>Left click</li><li>Right click</li><li>Double click</li><li>Left button… | Left click | The kind of click to perform |
| Send physical click | N/A | Boolean value | False | Specify whether to physically move the mouse cursor over the element prior to clicking. A physical click is required for cases where emulated clicks don't perform the intentional action on the elemen… |
| Wait for page to load | N/A | Boolean value | True | Specify whether to wait for the new web page to load completely after clicking the link |
| Timeout for webpage to load | No | Numeric value | 60 | Set the time in seconds for page to load before the action throws an error. |
| If a pop-up dialog appears | N/A | <ul><li>Close it</li><li>Press a button</li><li>Do nothing</li></ul> | Do nothing | Specify what to do if a pop-up dialog appears after clicking the link. |
| Dialog button to press | Yes | Text value | OK | Enter the dialog button to press if a pop-up dialog appears. |

Exceções: Element with specified CSS selector not found.; Failed to click UI element.

## Click download link on web page

Select a link in a web page that results in downloading a file. > [!IMPORTANT] > The **Click download link on web page** action only works in Internet Explorer, which reached the end of its lifecycle. Use HTTP actions instead.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the UI element on web page to click. |
| Destination folder | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to save the downloaded file to. |

Produz: ``DownloadedFile`` (File)

Exceções: Failed to download file.; Element with specified CSS selector not found.; Failed to click UI element.; Failed to save file.

## Run JavaScript function on web page

Run a JavaScript function on the web page and get the returned result. > [!NOTE] > The migration to the Manifest V3 browser extensions affects this action. To find more information about Manifest V3 and how it affects the **Run JavaScript function on web page** action, see Migration to Manifest V3. ##### Input parameters | Argument | Optional | Accepts | Default value | Description | |-----|-----|-----|-----|-----| | Web browser instance | No | Web browser instance | | Enter or choose the variab

Produz: ``Result`` (Text value)

Exceções: Failed to run :::no-loc text="JavaScript":::.

## Hover mouse over element on web page

Hover the mouse over an element of a web page.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to work with. |
| UI element | No | UI element |  | Select the UI element on web page to hover. |
| Move mouse to hover | No | Boolean value | False | Specify whether to physically move the mouse cursor over the element in order to hover the UI element. A physical hover is required for cases where emulated hover doesn't perform the intentional acti… |

Exceções: Failed to hover over element.

## Close web browser

Closes a web browser window.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Web browser instance | No | Web browser instance |  | Enter or choose the variable that contains the web browser instance to close. |

Exceções: Failed to close the web browser.
