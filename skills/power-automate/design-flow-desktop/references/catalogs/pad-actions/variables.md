# Variables actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/variables

To manually create a variable in a desktop flow, deploy the **Set variable** action. This action requires you to provide a name and a value for the new variable. :::image type="content" source="media/variables/set-var-action-properties.png" alt-text="Screenshot of the Set variable action."::: > [!IMPORTANT] > Reserved keywords can't be used as variable names. For the full list of reserved keywords go to Reserved keywords in desktop flows. To increase or decrease the value of a numeric variable, use the **Increase variable** and **Decrease variable** actions, respectively. :::image type="conten

Ações: 36

## Create new data table

Creates a new data table variable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| New table | No | Datatable |  | The input data table |

Produz: `DataTable` (Datatable)

## Insert row into data table

Inserts a row at the end or before a specific index value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must have been previously specified by an action that produces a data table variable |
| Into location | N/A | End of data table, Before row index | End of data table | Specify whether to insert the new row at the end of the data table or before a specified row index |
| Row index | No | Numeric value |  | Insert the row index value to be used when before row index is specified as the into location parameter |
| New value(s) | No | List, Datarow |  | This parameter accepts a list or datarow variable where the column count should match the column count in the data table |

Exceções: Item index is out of range; Invalid input arguments; Incompatible type error

## Delete row from data table

Delete a data table row at the corresponding row index.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must be specified by an action that produces a data table variable |
| Row index | No | Numeric value |  | The row index within a data table that should be deleted |

Exceções: Item index is out of range

## Update data table item

Update a data table row item on a defined column.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must have been previously specified by an action that produces a data table variable. |
| Column | No | Text value |  | The column name or index of the item to update. |
| Row | No | Numeric value |  | The row index of the item to update. |
| New value | No | Text value |  | The new value to update at the specified row index and column. |

Exceções: Item index is out of range; Column name doesn't exist; Column index is out of range; Incompatible type error

## Find or replace in data table

Finds and/or replaces data table values.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must have been previously specified by an action that produces a data table variable |
| Search mode | N/A | Find, Find and replace | Find | The mode to search with (find or find and replace) |
| All matches | N/A | Boolean value | True | Specify whether to find or replace text in all the matching cells found or the first matching cell only |
| Text to find | No | Text value |  | The text to find in the data table |
| Find using a regular expression | N/A | Boolean value | False | Specify whether to use a regular expression to match the cell contents with the text to find |
| Match case | N/A | Boolean value | False | Specify whether to search for case-sensitive data |
| Match entire cell contents | N/A | Boolean value | False | Specify whether to search for cells that contain just the specified text |
| Text to replace with | No | Text value |  | The text used to replace the matching cells |
| Search by | N/A | Everywhere, On column | Everywhere | The order in which to search for the text (everywhere, or on column) |
| Column index or name | No | Text value |  | The column header or index value |

Produz: `DataTableMatches` (Datatable)

Exceções: Provided regular expression is invalid; Column name doesn't exist; Column index is out of range; Incompatible type error

## Insert column into data table

Inserts a column at the end or before a specific index value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must be specified by an action that produces a data table variable. |
| Into location | N/A | End of data table, Before column index | End of data table | Specify whether to insert the new column at the end of the data table or before a specified column index. |
| Column name | No | Text value |  | Specify the header of the new column. |
| Column index | No | Numeric value |  | Specify the column index value that is utilized when the **Before column index** option is selected for the **Into location** parameter. |

Exceções: Column index is out of range; Duplicate column name

## Delete column from data table

Delete a data table column at the specified column index or column name.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must be specified by an action that produces a data table variable. |
| Specify column with | N/A | Name, Index | Name | Specify whether to find the column by name or index. |
| Column name | No | Text value |  | The name of the column that should be deleted. |
| Column index | No | Numeric value |  | The index of the column that should be deleted. Column indexes start from 0. |

Exceções: Column name doesn't exist; Column index is out of range

## Delete empty rows from data table

Deletes the rows of the data table that have all of their cells empty.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. This variable must have been previously specified by an action that produces a data table variable |

## Delete duplicate rows from data table

Deletes all the rows that are duplicate from the data table, if the values have the same data type in each column.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |

Exceções: Type mismatch in the cells of a column

## Clear data table

Deletes all the rows of the data table, keeping table headers unaffected.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |

## Sort data table

Sorts the data table rows in ascending or descending order by the specified column, if all its values have the same data type.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |
| Specify column with | N/A | Name, Index | Name | Specify whether to find the column by name or index. |
| Column name | No | Text value |  | The name of the column that should be sorted. |
| Column index | No | Numeric value |  | The index of the column that should be sorted. Column indexes start from 0. |
| Order | N/A | Ascending, Descending | Ascending | The order to sort the data table. |

Exceções: Column name doesn't exist; Column index is out of range; Type mismatch in the cells of a column

## Filter data table

Filters the data table rows based on the applied rules. In the action's built-in wizard that helps you create the filters needed, you can apply multiple filters to different columns that are defined by name or index. Every filter is composed of a specific column it targets, an operator that is selected, and the value that is assigned to it. In addition, multiple filters are applied together via AND and/or OR rules. AND rules are resolved first in the resulting filter expression, followed by the

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |
| Filters to apply | No | Filtering rules as defined by the user | N/A | Filtering rules applied to the defined columns |
| Match case | N/A | Boolean value | True | Specify whether to search for case-sensitive data. Applies only in filters: Equal to, Not equal to, Contains, Does not contain, Starts with, Does not start with, Ends with, Does not end with. |

Produz: `FilteredDataTable` (Datatable)

Exceções: Column name doesn't exist; Column index is out of range; Type mismatch in the cells of a column

## Merge data tables

Merges two data tables together, specifying the merging behavior in case their number of columns is different.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| First data table | No | Datatable |  | The first data table variable to work with. This is also the action's produced variable that holds the merged data table |
| Second data table | No | Datatable |  | The second data table that is merged into the first data table |
| Merge mode | N/A | Add extra columns, Ignore extra columns, Error on extra columns | Add extra columns | The merging behavior that is applied when the tables don't have the same number of columns |

Exceções: Missing Schema

## Join data tables

Joins two data tables based on the specified join rule. In the action's built-in wizard that helps you create the join rules needed, you can set multiple rules by specifying the column from the first and the second datatable accordingly, and the comparison operator that applies between them.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| First data table | No | Datatable |  | The first data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |
| Second data table | No | Datatable |  | The second data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |
| Join operation | N/A | Inner, Left, Full | Inner | The join operation that is used to join the two tables |
| Join rules | No | Join rules as defined by the user | N/A | Define the columns and the operation to be used for joining the two data tables |

Produz: `JoinedDataTable` (Datatable)

Exceções: Column name doesn't exist; Column index is out of range

## Read from CSV text variable

Generates a data table from a CSV text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| CSV text | No | Text value |  | The CSV text variable to read. |
| Trim fields | N/A | Boolean value | True | Specifies whether to automatically trim off the leading and trailing whitespaces of the extracted cells. |
| First line contains column names | N/A | Boolean value | False | Specifies whether to use the first row of the CSV text to set the column names of the resulting data table. Enable this option to avoid reading the names as data into the table. Subsequent actions mi… |
| Get CSV fields as text | N/A | Boolean value | False | Specify whether to retrieve the content of the CSV text fields purely as text or as the closest matching type. For example, Date Time for dates and Numeric for numbers. |
| Columns separator | N/A | Predefined, Custom, Fixed Column Widths | Predefined | Specifies whether to use a predefined columns separator, a custom separator, or fixed column widths. |
| Separator | N/A | System default, Comma, Semicolon, Tab | System default | The column-separator to parse the CSV text. |
| Custom separator | No | Text value |  | The custom column-separator to use for parsing the CSV text. |
| Fixed column widths | No | Text value |  | The fixed column-widths to use for parsing the CSV text. Separate the widths using commas, spaces, tabs, or newlines. |

Produz: `CSVTable` (Datatable)

Exceções: CSV parsing failed

## Convert data table to text

Converts a data table to a CSV text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table variable to work with. The specified variable must be defined through an action that generates a data table variable. |
| Include column names | N/A | Boolean value | False | Specifies whether the column names of the variant specified should become the first row of the CSV text. |
| Use custom columns separator | N/A | Boolean value | False | Specifies whether to use a custom column separator or a predefined column separator. |
| Separator | N/A | System default, Comma, Semicolon, Tab | System default | The column separator to use in the specified CSV text. |
| Custom columns separator | No | Text value |  | The custom column separator to use in the specified CSV text. |

Produz: `CSVText` (Text value)

Exceções: Conversion failed

## Truncate number

Get the integral or fractional digits of a numeric value, or round up the value to a specified number of decimal places.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Number to truncate | No | Numeric value |  | The number or variable that holds the numeric value to truncate/round up |
| Operation | N/A | Get integer part, Get decimal part, Round number | Get integer part | Specifies the operation to perform on the given number |
| Decimal places | Yes | Numeric value | 3 | The number of decimal places to round the given number up to. Enter 0 to return an integer as a result |

Produz: `TruncatedValue` (Numeric value)

## Generate random number

Generate a random number or a list of random numbers that fall between a minimum and maximum value.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Minimum value | Yes | Numeric value | 0 | The lower boundary for the random number(s) to generate |
| Maximum value | Yes | Numeric value | 100 | The upper boundary for the random number(s) to generate |
| Generate multiple numbers | N/A | Boolean value | False | Specifies whether to generate a single random number or a list of random numbers |
| How many numbers | Yes | Numeric value | 10 | Specifies how many random numbers to generate |
| Allow duplicates | N/A | Boolean value | False | Specifies whether to permit or prevent the same number from appearing more than once in the random numbers list |

Produz: `RandomNumber` (Numeric value), `RandomNumbers` (List of Numeric values)

Exceções: Failed to generate random number

## Clear list

Remove all items from a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| List to clear | No | List of General values |  | A list variable to remove its elements |

## Remove item from list

Remove one or multiple items from a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Remove item by | N/A | Index, Value | Index | Specifies whether to remove the item at a specified index or the item(s) with a specific value |
| At index | No | Numeric value |  | The index number of the item to remove |
| With value | No | General value |  | The item to remove |
| Remove all item occurrences | N/A | Boolean value | False | Removes all the occurrences that match the item specified |
| From list | No | List of General values |  | The list with items to remove |

Exceções: Item index is out of range; Item not found

## Sort list

Sort the items of a list. Use items of the same type.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| List to sort | No | List of General values |  | The variable that holds the list to sort |
| Sort by list item's properties | N/A | Boolean value | False | If the list items are objects (such are files, folders, etc.), enable this option to sort the item by a specific property. Leave this option disabled to sort the elements by their default property (f… |
| First property to sort by | Yes | Text value |  | The name of an item's property to sort the list by. Refer to the help file for the property names of each object |
| Sort | N/A | Ascending, Descending | Ascending | Specifies whether to sort by the first property ascending or descending |
| Second property to sort by | Yes | Text value |  | The name of a second property to sort the list by |
| Sort | N/A | Ascending, Descending | Ascending | Specifies whether to sort by the second property ascending or descending |
| Third property to sort by | Yes | Text value |  | The name of a third property to sort the list by |
| Sort | N/A | Ascending, Descending | Ascending | Specifies whether to sort by the third property ascending or descending |

## Shuffle list

Create a random permutation of a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| List to shuffle | No | List of General values |  | The variable that contains the list to shuffle |

## Merge lists

Merge two lists into one.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| First list | No | List of General values |  | The first list of items to merge |
| Second list | No | List of General values |  | The second list of items to merge |

Produz: `OutputList` (List of General values)

Exceções: The lists supplied are of incompatible types

## Reverse list

Reverse the order of the items of a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| List to reverse | No | List of General values |  | The list whose items order to reverse |

## Remove duplicate items from list

Remove the multiple occurrences of items in a list, so that in the resulting list each item is unique.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| List to remove duplicate items from | No | List of General values |  | The list variable to remove duplicate items from |
| Ignore text case while searching for duplicate items | N/A | Boolean value | False | Specifies whether to perform case insensitive comparison of text while searching for duplicate items (only applies to lists made of text items) |

## Find common list items

Compare two lists and create a new list with the items that are common to both.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| First list | No | List of General values |  | The variable that contains the first list to compare |
| Second list | No | List of General values |  | The variable that contains the second list to compare |

Produz: `IntersectionList` (List of General values)

## Subtract lists

Compare two lists and create a new list with the items that are in the first list but not in the second.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| First list | No | List of General values |  | The variable that holds the first list to compare |
| Second list | No | List of General values |  | The variable that holds the second list to compare |

Produz: `ListDifference` (List of General values)

## Retrieve data table column into list

Convert the contents of a data table column into a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Data table | No | Datatable |  | The data table with the column to convert into a list |
| Column name or index | No | Text value |  | The column name, if column names are defined, or the index number of the column to retrieve |

Produz: `ColumnAsList` (List of General values)

Exceções: Column name doesn't exist; Column index is out of range

## Convert JSON to custom object

Convert a JSON string to a custom object.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| JSON | No | Text value |  | A JSON text, or a previously created variable containing one, to convert it to a custom object |

Produz: `JsonAsCustomObject` (General value)

Exceções: Error parsing the JSON

## Convert custom object to JSON

Convert a custom object to a JSON string.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Custom object | No | Custom object |  | The custom object to convert to JSON |

Produz: `CustomObjectAsJson` (Text value)

Exceções: Error parsing the custom object

## Add item to list

Append a new item to a list.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Add item | No | General value |  | A value or a variable to add to the list. Provide a list of values to append multiple elements. If the list has a specific type of elements, the new element is converted over to that type |
| Into list | No | List of General values |  | A list variable to append the new elements to |

Produz: `NewList` (List of General values)

## Create new list

Create a new empty list.

Produz: `List` (List of General values)

## Increase variable

Increase the value of a variable by a specific amount.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Variable name | No | Numeric value |  | The numeric value to increase |
| Increase by | No | Numeric value |  | A numeric value, or a previously created variable containing one, to increase the variable by |

## Decrease variable

Decrease the value of a variable by a specific amount.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Variable name | No | Numeric value |  | A numeric value, or a previously created variable containing one, to decrease the variable by |
| Decrease by | No | Numeric value |  | A numeric value, or a previously created variable containing one, to decrease the variable by |

## Run Power Fx expression

Runs the provided Power Fx expression. >[!NOTE] >This action is only available for Power Fx enabled desktop flows (preview).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Expression | No | * |  | The Power Fx expression to run |

## Set variable

Set the value of a new or existing variable, create a new variable or overwrite a previously created variable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| To | No | * |  | The value to assign to the variable |

Produz: `NewVar` (*)
