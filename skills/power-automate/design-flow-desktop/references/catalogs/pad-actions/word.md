# Word actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/word

The Word automation feature enables you to seamlessly interact with Word files stored either locally or in the cloud. To begin, you need to create a Word instance using either the 'Launch Word' or 'Attach to running Word' action. This instance serves as the input parameter for the rest of the actions in the group, allowing you to easily perform actions on the desired Word file. Currently, the below actions are available: * **Launch Word:** When this action is triggered in Power Automate for desktop, it opens a Word document and creates a Word instance that can be used in subsequent Word action

Ações: 8

## Launch Word

Opens a new Word instance or opens a Word document.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Launch Word | N/A | With a blank document, and open the following document | With a blank document | Specify whether to open a new Word document, or an existing one |
| Document path | No | File |  | The full path of the existing Word document to open |
| Make instance visible | N/A | Boolean value | True | Specify whether to make the Word window visible or hide it |
| Open as ReadOnly | N/A | Boolean value | False | Specify whether to open the stored document in read-only mode or not |
| Read protection password | Yes | Direct encrypted input or Text value |  | The read protection password on the Word document, if it's password protected |
| Write protection password | Yes | Direct encrypted input or Text value |  | The write protection password on the Word document, if it's password protected |

Produz: ``WordInstance`` (Word instance)

Exceções: Failed to launch Word; The Word document was not found; Failed to open existing Word document; Failed to launch Word application; Word application is not installed

## Attach to running Word

Attaches to a Word document that's already open.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Document name | No | File |  | The name or the path of the Word document to attach to |

Produz: ``WordInstance`` (Word instance)

Exceções: Failed to attach to Word document; Specified Word document not found; Failed to launch Word

## Save Word

Saves a previously launched Word instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Word instance | No | Word instance |  | The Word instance to save. This variable must have been previously specified in a **Launch Word** or **Attach to running Word** action. |
| Save mode | N/A | Save document, Save document as | Save document | How to save the document of this instance. |
| Document format | N/A | All available formats from Word app | Default (From Extension) | The format of the document. |
| Document path | No | File |  | The full path of the document. Insert the desired document file extension according to the selection in the **Document format** parameter. |

Exceções: Failed to save Word; The Word instance or the Word document is not initialized; The operation cannot be performed on a read-only document

## Close Word

Closes a Word instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Word instance | No | Word instance |  | The Word instance to close. This variable must have been previously specified in a **Launch Word** or **Attach to running Word** action. |
| Before closing Word | N/A | Do not save document, Save document, Save document as | Don't save document | Specify whether and how to save the document of this instance before closing that instance. |
| Document format | N/A | All available formats from Word app | Default (From Extension) | The format of the document. |
| Document path | No | File |  | The full path of the document. Insert the desired document file extension according to the selection in the Document format parameter. |

Exceções: Failed to close Word; Failed to save Word; The operation cannot be performed on a read-only document

## Read from Word document

Reads the text content from a document of a Word instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Word instance | No | Word instance | The Word instance to work with | This variable must have been previously specified in a **Launch Word** or **Attach to running Word** action |
| Retrieve | N/A | Whole document/Pages/Bookmark | Whole document | Whether to retrieve the content of the whole document, of specific pages, or a bookmark |
| Page | No | Numeric value | 1 | The pages of the Word document to be read. A range of pages or a list can be provided as *2-5*, which will retrieve content from page 2 to page 5 or 2,3,7, retrieve content from 2,3,7 pages |
| Bookmark | No | Text value |  | The bookmark of the Word document to be read |

Produz: `WordData` (Text value)

Exceções: Failed to read the content from a Word document; The Word instance or the Word document is not initialized

## Write to Word document

Write or append text to a Word file.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Word instance | No | Word instance | The Word instance to work with | This variable must have been previously specified in a **Launch Word** or **Attach to running Word** action |
| Text to write | Yes | General value | The text to write in the specified Word document |  |
| Append new line | N/A | Boolean value | True | Specifies whether to append a new line at the start of the overall text to write to the document |
| Write text to | N/A | Beginning of Word file/End of Word file/Before of Bookmark/After of Bookmark | Beginning of Word file | Specifies the position of the Word document where the text will be appended |
| Bookmark | No | Text value | The target bookmark in the Word document where the text wil… | This action appends text before or after of the specified bookmark in the Word document |

Exceções: The Word instance or the Word document is not initialized; The operation cannot be performed on a read-only document; The write operation on the Word document instance failed

## Insert image in Word document

Insert an image to a Word file.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Word instance | No | Word instance | The Word instance to work with | This variable must have been previously specified in a **Launch Word** or **Attach to running Word** action |
| Insert image to | N/A | Beginning of Word file/End of Word file/Before of Bookmark/After of Bookmark/Be… | Beginning of Word file | Specifies the position of the Word document that image will be appended |
| Insert image from | N/A | File/Clipboard | File | The location of the image to be inserted in the specified Word document |
| Image path | No | File |  | The full path of the image to be inserted |
| Text to find | No | Text value | The text to find in the Word document for inserting image | Image will be appended before or after any occurrence of the specified text |
| Bookmark | No | Text value | The target bookmark in the Word document where the image wi… |  |

Exceções: The Word instance or the Word document is not initialized; The operation cannot be performed on a read-only document; Failed to insert image

## Find and replace words in Word document

Finds text and replaces it with another in the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Word instance | No | Word instance | The Word instance to work with | This variable must have been previously specified in a **Launch Word** or **Attach to running Word** action |
| All matches | N/A | Boolean value | False | Whether to find/ and replace text in all the matching occurrences found or in the first matching occurrence only |
| Text to find | No | Text value | The text to find in the worksheet |  |
| Text to replace with | No | Text value |  | The text used to replace the matching cells |
| Use wildcards | N/A | Boolean value | False | Whether to use wildcards for the text to find |
| Match case | N/A | Boolean value | False | Whether to search for case-sensitive data |
| Match whole words only | N/A | Boolean value | False | Whether to search for words that are the same as the specified text |

Exceções: Failed to replace text in Word document; The Word instance or the Word document is not initialized; The operation cannot be performed on a read-only document
