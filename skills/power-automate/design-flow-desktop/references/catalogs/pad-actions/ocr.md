# OCR actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/ocr

Power Automate enables users to read, extract, and manage data within files through optical character recognition (OCR). To create an OCR engine and extract text from images and documents, use the **Extract text with OCR** action. The following example extracts text from the entire specified image. !Screenshot of the Extract text with OCR action. All OCR actions can create a new OCR engine variable or use an existing one. You can use existing OCR engine variables in any action that offers OCR capabilities. Power Automate supports the Windows OCR and Tesseract engines. To configure the selected

Ações: 4

## Use the Windows OCR engine

The default OCR engine in Power Automate is the Windows OCR engine. To extract texts using the Windows OCR engine, you must install the appropriate language pack for the language you want to extract. If the appropriate language pack isn't installed, Power Automate throws an error, prompting you to install it. To find more information regarding downloading and installing language packs, go to Language packs for Windows. After installing the appropriate language pack, extend the **OCR engine setti

## Use the Tesseract OCR engine

> [!NOTE] > To make use of the Tesseract OCR engine, make sure the machine's CPU supports AVX2 instruction set. Apart from the Windows OCR engine, Power Automate supports the Tesseract engine. This engine can extract text in five languages without further configuration: English, German, Spanish, French, and Italian. To extract text in a language outside the mentioned list, enable the **Use other languages** option in the **OCR engine settings** of the OCR action. When this option is enabled, the

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| If text | N/A | Exists, Doesn't exist | Exists | Specifies whether to check if the text exists or not on the given source to analyze |
| OCR engine type | No | Windows OCR engine, Tesseract engine, OCR engine variable | OCR engine variable | The OCR engine type to use. Select a preconfigured OCR engine or set up a new one. |
| OCR engine variable | No | OCREngineObject |  | The engine to use for the OCR operation |
| Text to find | No | Text value |  | The text to search for in the specified source |
| Is regular expression | N/A | Boolean value | False | Specifies whether to use a regular expression to find the specified text |
| Search for text on | N/A | Entire screen, Foreground window | Entire screen | Specifies whether to search for the specified text on the entire visible screen or just the foreground window |
| Search mode | N/A | Whole of specified source, Specific subregion only, Subregion relative to image | Whole of specified source | Specifies whether to scan the entire screen (or window) or a narrowed down subregion of it |
| Image(s) | No | List of Images |  | The image(s) specifying the subregion (relative to the top left corner of the image) to scan for the supplied text |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion to scan for the supplied text |
| Tolerance | Yes | Numeric value | 10 | Specifies how much the image(s) searched for can differ from the originally chosen image |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion to scan for the supplied text |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion relative to the specified image to scan for the supplied text |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion to scan for the supplied text |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion relative to the specified image to scan for the supplied text |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion to scan for the supplied text |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion relative to the specified image to scan for the supplied text |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion relative to the specified image to scan for the supplied text |
| Windows OCR language | N/A | Chinese (Simplified), Chinese (Traditional), Czech, Danish, Dutch, English, Fin… | English | The language of the text that the Windows OCR engine detects |
| Use other language | N/A | Boolean value | False | Specifies whether to use a language not given in the 'Tesseract language' field |
| Tesseract language | N/A | English, German, Spanish, French, Italian | English | The language of the text that the Tesseract engine detects |
| Language abbreviation | No | Text value |  | The Tesseract abbreviation of the language to use. For example, if the data is 'eng.traineddata', set this parameter to 'eng' |
| Language data path | No | Text value |  | The path of the folder that holds the specified language's Tesseract data |
| Image width multiplier | No | Numeric value | 1 | The width multiplier of the image |
| Image height multiplier | No | Numeric value | 1 | The height multiplier of the image |
| Image matching algorithm | N/A | Basic, Advanced | Basic | Which image algorithm to use when searching for image |

Produz: `LocationOfTextFoundX` (Numeric value), `LocationOfTextFoundY` (Numeric value)

Exceções: Can't check if text exists in non-interactive mode; Invalid subregion coordinates; Failed to analyze text with OCR; Failed to create the OCR engine; Data path folder doesn't exist; The selected Windows language pack isn't installed on the machine; OCR engine not alive

## Wait for text on screen (OCR)

Wait until a specific text appears/disappears on the screen, on the foreground window, or relative to an image on the screen or foreground window using OCR.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Wait for text to | N/A | Appear, Disappear | Appear | Specifies whether to wait for the text to appear or disappear |
| OCR engine type | No | Windows OCR engine, Tesseract engine, OCR engine variable | OCR engine variable | The OCR engine type to use. Select a preconfigured OCR engine or set up a new one. |
| OCR engine variable | No | OCREngineObject |  | The engine to use for the OCR operation |
| Text to find | No | Text value |  | The text to search for in the specified source |
| Is regular expression | N/A | Boolean value | False | Specifies whether to use a regular expression to find the specified text |
| Search for text on | N/A | Entire screen, Foreground window | Entire screen | Specifies whether to search for the specified text on the entire visible screen or just the foreground window |
| Search mode | N/A | Whole of specified source, Specific subregion only, Subregion relative to image | Whole of specified source | Specifies whether to scan the entire screen (or window) or a narrowed down subregion of it |
| Image(s) | No | List of Images |  | The image(s) specifying the subregion (relative to the top left corner of the image) to scan for the supplied text |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion to scan for the supplied text |
| Tolerance | Yes | Numeric value | 10 | Specifies how much the image(s) searched for can differ from the originally chosen image |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion to scan for the supplied text |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion relative to the specified image to scan for the supplied text |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion to scan for the supplied text |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion relative to the specified image to scan for the supplied text |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion to scan for the supplied text |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion relative to the specified image to scan for the supplied text |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion relative to the specified image to scan for the supplied text |
| Windows OCR language | N/A | Chinese (Simplified), Chinese (Traditional), Czech, Danish, Dutch, English, Fin… | English | The language of the text that the Windows OCR engine detects |
| Use other language | N/A | Boolean value | False | Specifies whether to use a language not given in the 'Tesseract language' field |
| Tesseract language | N/A | English, German, Spanish, French, Italian | English | The language of the text that the Tesseract engine detects |
| Language abbreviation | No | Text value |  | The Tesseract abbreviation of the language to use. For example, if the data is 'eng.traineddata', set this parameter to 'eng' |
| Language data path | No | Text value |  | The path of the folder that holds the specified language's Tesseract data |
| Image width multiplier | No | Numeric value | 1 | The width multiplier of the image |
| Image height multiplier | No | Numeric value | 1 | The height multiplier of the image |
| Image matching algorithm | N/A | Basic, Advanced | Basic | Which image algorithm to use when searching for image |
| Fail with timeout error | N/A | Boolean value | False | Specify whether you want the action to wait indefinitely or fail after a set time period |

Produz: `LocationOfTextFoundX` (Numeric value), `LocationOfTextFoundY` (Numeric value)

Exceções: Can't check if text exists in non-interactive mode; Invalid subregion coordinates; Failed to analyze text with OCR; Failed to create the OCR engine; Data path folder doesn't exist; The selected Windows language pack isn't installed on the machine; OCR engine not alive; Timeout error

## Extract text with OCR

Extract text from a given source using the given OCR engine.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| OCR engine | No | Windows OCR engine, Tesseract engine, OCR engine variable | OCR engine variable | The OCR engine type to use. Select a preconfigured OCR engine or set up a new one |
| OCR engine variable | No | OCREngineObject |  | The engine to use for the OCR operation |
| OCR source | N/A | Screen, Foreground window, Image on disk | Screen | The source of the image to perform the OCR operation on |
| Image file path | No | File |  | The path of the image to perform the OCR operation on |
| Search mode | N/A | Whole of specified source, Specific subregion only, Subregion relative to image | Whole of specified source | The selected mode for the OCR operation |
| Image | No | List of Images |  | The image to use for narrowing down the scan to a subregion that is relative to the specified image |
| Tolerance | Yes | Numeric value | 10 | Specifies how much the image can differ from the originally chosen image |
| X1 | Yes | Numeric value |  | The start X coordinate of the subregion to narrow down the scan |
| X2 | Yes | Numeric value |  | The end X coordinate of the subregion to narrow down the scan |
| Y1 | Yes | Numeric value |  | The start Y coordinate of the subregion to narrow down the scan |
| Y2 | Yes | Numeric value |  | The end Y coordinate of the subregion to narrow down the scan |
| Windows OCR language | N/A | Chinese (Simplified), Chinese (Traditional), Czech, Danish, Dutch, English, Fin… | English | The language of the text that the Windows OCR engine detects |
| Use other language | N/A | Boolean value | False | Specifies whether to use a language not given in the 'Tesseract language' field |
| Tesseract language | N/A | English, German, Spanish, French, Italian | English | The language of the text that the Tesseract engine detects |
| Language abbreviation | No | Text value |  | The Tesseract abbreviation of the language to use. For example, if the data is 'eng.traineddata', set this parameter to 'eng' |
| Language data path | No | Text value |  | The path of the folder that holds the specified language's Tesseract data |
| Image width multiplier | No | Numeric value | 1 | The width multiplier of the image |
| Image height multiplier | No | Numeric value | 1 | The height multiplier of the image |
| Wait for image to appear | N/A | Boolean value | True | Specifies whether to wait or not for the image to appear on the screen or foreground window |
| Timeout | No | Numeric value | 5 | Specifies the time to wait for the operation to complete before the action fails |
| Image matching algorithm | N/A | Basic, Advanced | Basic | Which image algorithm to use when searching for image |

Produz: `OcrText` (Text value)

Exceções: Failed to extract text with OCR; Image file not found; Landmark image not found; Can't get text from screen in non-interactive mode; Failed to create the OCR engine; Data path folder doesn't exist; The selected Windows language pack isn't installed on the machine; OCR engine not alive
