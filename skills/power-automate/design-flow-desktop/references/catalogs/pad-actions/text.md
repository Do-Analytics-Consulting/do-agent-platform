# Text actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/text

Text actions enable you to handle, manipulate, and convert text values in your desktop flows. To merge a list of text values and create a single value, use the **Join text** action. The action requires you to specify the list and a delimiter. To split a single text value into a list, deploy the **Split text** action, and specify the text value and the delimiters to separate the list items. To replace a subtext in a text, use the **Replace text** action. The following example replaces the text **Product Characteristics** with **Characteristics**. !Screenshot of the Replace text action. Search a

Ações: 20

## Use the Recognize entities in text action

Desktop flows enable you to extract various entities from texts in natural language, such as numbers, dates, and measurement units, through the **Recognize entities in text** action. !Screenshot of the Recognize entities in text action The **Recognize entities in text** action gets a text or a variable containing text and returns a data table containing the results. Each entity returns different results based on its structure, but all the data tables contain an **Original text** field that store

## Append line to text

Appends a new line of text to a text value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Original text | No | Text value |  | The original text |
| Line to append | Yes | Text value |  | The text to add on as a new line |

Produz: `Result` (Text value)

## Get subtext

Retrieve a subtext from a text value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Original text | No | Text value |  | The text to retrieve a section of text from |
| Start index | N/A | Start of text, Character position | Character position | Specify how to find the starting point for text retrieval |
| Character position | No | Numeric value |  | The position of the first character to retrieve. This value is a zero-based index, counting from zero for the first character |
| Length | N/A | End of text, Number of chars | Number of chars | Specify whether the subtext continues to the end of the text, or includes only a certain number of characters |
| Number of chars | No | Numeric value |  | The number of characters to retrieve |

Produz: `Subtext` (Text value)

Exceções: Start index or length are out of range

## Crop text

Retrieves a text value that occurs before, after or between the specified text flag(s) in a given text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Original text | No | Text value |  | The text to retrieve a section of text from |
| Mode | N/A | Get text before the specified flag, Get text after the specified flag, Get text… | Get text before the specified flag | Specify whether to retrieve the text before, after, or between flags. |
| Start flag | No | Text value |  | The retrieved text will be after this flag. The flag can be any character or text |
| End flag | No | Text value |  | The retrieved text will be before this flag. The flag can be any character or text |
| Ignore case | N/A | Boolean value | False | Specify whether to find the flags using case-sensitive or case-insensitive matching |

Produz: `CroppedText` (Text value), `IsFlagFound` (Boolean value)

## Pad text

Creates a fixed length text by adding characters to the left or to the right of an existing text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to pad | Yes | Text value |  | The text to lengthen |
| Pad | N/A | Left, Right | Left | Specify whether to add characters to the left or right of the existing text |
| Text for padding | Yes | Text value |  | The character or text that will be added to lengthen the original text |
| Total length | Yes | Numeric value | 10 | The total character length of the final padded text. The text for padding will be repeatedly added until the final text is of the specified length |

Produz: `PaddedText` (Text value)

## Trim text

Removes all occurrences of white space characters (such as space, tab, or new line) from the beginning and/or end of an existing text. The **Trim text** action receives a text value as an input and produces a text output according to the **What to trim** parameter. The available options of the **What to trim** parameter are the following: - whitespace characters from the beginning - whitespace characters from the end - whitespace characters from the beginning and end

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to trim | Yes | Text value |  | Text to trim |
| What to trim | N/A | whitespace characters from the beginning, whitespace characters from the end, w… | whitespace characters from the beginning and end | Specify where white space characters will be removed from |

Produz: `TrimmedText` (Text value)

## Reverse text

Reverses the order of letters in a text string.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to reverse | No | Text value |  | The text to reverse |

Produz: `ReversedText` (Text value)

## Change text case

Changes the casing of a text to uppercase, lowercase, title case or sentence case.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to convert | Yes | Text value |  | The text to convert |
| Convert to | N/A | Upper case, Lower case, Title case, Sentence case | Upper case | Specify the text case style to use |

Produz: `TextWithNewCase` (Text value)

## Convert text to number

Converts a text representation of a number to a variable that contains a numeric value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to convert | No | Text value |  | A text variable containing only a number, to convert to a numeric value variable. Spaces are ignored, but non-number text throws an exception |

Produz: `TextAsNumber` (Numeric value)

Exceções: Provided text value can't be converted into a valid number

## Convert number to text

Converts a number to text using a specified format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Number to convert | No | Numeric value |  | A numeric value to convert to text |
| Decimal places | Yes | Numeric value | 2 | The number of decimal places that will be included before truncation. Zeros can also be added to the end to pad the text in this way |
| Use thousands separator | N/A | Boolean value | True | Specify whether or not to use punctuation as a 1000 separator |

Produz: `FormattedNumber` (Text value)

## Convert text to datetime

Converts a text representation of a date and/or time value to a datetime value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to convert | No | Text value |  | The text to convert to a datetime value. This text must be in a recognizably datetime value format |
| Date is represented in custom format | N/A | Boolean value | False | Specify whether the text to convert contains a representation of the date and time in a nonstandard, nonrecognizable format |
| Custom format | No | Text value |  | The format in which the date is stored in the text. A custom format can be expressed as, for example, yyyyMMdd for date and hhmmss for time |

Produz: `TextAsDateTime` (Datetime)

Exceções: Provided text value can't be converted into a valid datetime

## Convert datetime to text

Converts a datetime value to text using a specified custom format.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Datetime to convert | No | Datetime |  | The datetime value to convert to text |
| Format to use | N/A | Standard, Custom | Standard | Specify whether to use a standard datetime format, or create a custom one |
| Custom Format | No | Text value |  | The custom format to display the datetime value in. A datetime can be expressed as, for example, MM/dd/yyyy for date and hh:mm:sstt for time |
| Standard format | N/A | Short date, Long date, Short time, Long time, Full datetime (short time), Full … | Short date | The standard datetime format the action uses to display the datetime value |

Produz: `FormattedDateTime` (Text value)

## Create random text

Generates a text of specified length consisting of random characters. This action can be useful for generating passwords.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Use uppercase letters (A-Z) | N/A | Boolean value | True | Specify whether uppercase characters will be included in the generated text |
| Use lowercase letters (a-z) | N/A | Boolean value | True | Specify whether lowercase characters will be included in the generated text |
| Use digits (0-9) | N/A | Boolean value | True | Specify whether digits will be included in the generated text |
| Use symbols ( , . < > ? ! + - _ # $ ^ ) | N/A | Boolean value | True | Specify whether symbols will be included in the generated text |
| Minimum length | Yes | Numeric value | 6 | The minimum length of the random text. For a certain length of text, set the minimum and maximum values to that number |
| Maximum length | Yes | Numeric value | 10 | The maximum length of the random text. For a certain length of text, set the minimum and maximum values to that number |

Produz: `RandomText` (Text value)

## Join text

Converts a list into a text value by separating its items with a specified delimiter. To join all contents of a list into a single text value, use the **Join text** action. Begin by specifying the respective list to use in the **Specify list to join** property. You can choose the delimiters to separate the list items in the joined text by making the respective choice in the **Delimiter to separate list items** property dropdown list: - **None** creates a single, joined literal by combining all t

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Specify the list to join | No | List of Text values |  | The list to convert to text |
| Delimiter to separate list items | N/A | None, Standard, Custom | None | Specify whether to use no delimiter, a standard delimiter or a custom one |
| Custom delimiter | No | Text value |  | The character(s) to use as delimiter |
| Standard delimiter | N/A | Space, Tab, New line | Space | Specify the delimiter to use |
| Times | Yes | Numeric value | 1 | Specify how many times to use the specified delimiter |

Produz: `JoinedText` (Text value)

## Split text

Creates a list containing the substrings of a text that are separated by a specified delimiter or a regular expression.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| The text to split | No | Text value |  | The text to split |
| Delimiter type | N/A | Standard, Custom | Standard | Whether the used delimiter is of a standard or custom format |
| Custom delimiter | No | Text value |  | The character(s) that were used as a delimiter |
| Standard delimiter | N/A | Space, Tab, New line | Space | The delimiter used |
| Times | Yes | Numeric value | 1 | Specify how many times the delimiter is used |
| Is regular expression | N/A | Boolean value | False | Specify whether the delimiter will be a regular expression. A regular expression creates a range of possibilities for the delimiter. For example, '\d' means that the delimiter could be any digit |

Produz: `TextList` (List of Text values)

Exceções: Provided regular expression is invalid

## Parse text

Parses a text to find the first or all occurrences of a specified subtext or a regular expression pattern.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to Parse | No | Text value |  | The text to parse |
| Text to Find | No | Text value |  | The subtext or a regular expression to search for |
| Is regular expression | N/A | Boolean value | False | Specify whether the subtext is a regular expression. For example \d means that the subtext could be any digit |
| Start Parsing at Position | No | Numeric value |  | The position to start looking for the 'Text to Find'. The first position is zero, so use 0 to start from the beginning |
| First occurrence only | N/A | Boolean value | True | Specify whether to find the first occurrence only, or each occurrence of the 'Text to find' |
| Ignore case | N/A | Boolean value | False | Specify whether to find the specified text using case-sensitive or case-insensitive matching |

Produz: `Position` (Numeric value), `Positions` (List of Numeric values), `Match` (Text value), `Matches` (List of Text values)

Exceções: Provided regular expression is invalid

## Replace text

Replaces all occurrences of a specified subtext with another text. It can also be used with regular expressions.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to parse | No | Text value |  | The text to parse |
| Text to find | No | Text value |  | The subtext or a regular expression to search for |
| Use regular expressions for find and replace | N/A | Boolean value | False | Specify whether the subtexts are regular expressions. A regular expression creates a range of possibilities for the subtext. For example, '\d' means that the subtext could be any digit |
| Ignore case | N/A | Boolean value | False | Specify whether to find the subtext to replace using case-sensitive or case-insensitive matching |
| Replace with | No | Text value |  | The text or a regular expression to replace found text |
| Activate escape sequences | N/A | Boolean value | False | Specify whether to use special sequences. For example, '\t' in the replacement text will be interpreted as a tab |

Produz: `Replaced` (Text value)

## Escape text for regular expression

Escapes a minimal set of characters (\, *, +, ?, |, {, [, (,), ^, $,., #, and white space) by replacing them with their escape codes.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to escape | No | Text value |  | The text to escape |

Produz: `EscapedText` (Text value)

## Recognize entities in text

Recognizes entities in text, such as numbers, units, data/time and others expressed in natural language across multiple languages.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Text to recognize from | No | Text value |  | The text to recognize entities from |
| Entity type | N/A | Date time, Dimension, Temperature, Currency, Number range, Number, Ordinal, Per… | Date time | The type of entity to recognize (, Date time, Email, URL etc.) |
| Language | N/A | English, Chinese (Simplified), Spanish, Spanish (Mexico), Portuguese, French, G… | English | Specify the language of the text |

Produz: `RecognizedEntities` (Datatable)

## Create HTML content

Generates rich HTML content and stores it in a variable. This action allows users to create HTML content in a formatted and intuitive way, which is stored in a text variable. This variable can then be used in following actions, where HTML format is needed. This functionality primarily serves the email sending actions ‘Send email’, ‘Send Exchange email message’, and ‘Send email message through Outlook’ regarding their ‘Body’ input parameter. Specifically, the produced variable can be used as is i

Produz: ``HtmlContent`` (Text value)
