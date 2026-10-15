# Excel actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/excel

After setting an Excel instance, either with the **Launch Excel** or the **Attach to running Excel** action, you can further handle your Excel worksheets. To read and extract data from an Excel document, use the **Read from Excel worksheet** action. You can retrieve the value of a single cell or a data table. The following example reads the cells A1 through E5: :::image type="content" source="media\excel\read-from-excel-action-properties.png" alt-text="Screenshot of the Read from Excel worksheet action."::: When the flow runs, the action stores the data in a data table variable: :::image type=

Ações: 41

## Resize columns/rows in Excel worksheet

Resizes a selection of columns or rows in the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |
| Resize target | N/A | Column, Row | Column | Specify whether to resize columns or rows |
| Selection range | N/A | Single, Range, All available | Single | Specify whether to select a single column/row, a range of columns/rows or all the available columns/rows in the active worksheet |
| Column | No | Text value |  | The column's index number or letter. Column numbering starts from index 1. |
| Start column | No | Text value |  | The index or letter of the first column. Column numbering starts from index 1. |
| End column | No | Text value |  | The index or letter of the last column. Column numbering starts from index 1. |
| Row | No | Numeric value |  | The row's index number. The numbering starts from 1. |
| Start row | No | Numeric value |  | The index or the first row. The numbering starts from 1. |
| End row | No | Numeric value |  | The index or the last row. The numbering starts from 1. |
| Resize type | N/A | Autofit, Custom size | Autofit | Specify whether to autofit selected columns/rows or set a custom size |
| Width | No | Numeric value |  | The width of the selected columns |
| Height | No | Numeric value |  | The height of the selected rows |

Exceções: Failed to resize columns/rows

## Run Excel macro

Runs a specified macro on the document of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Macro | No | Text value |  | The macro to run. The text should consist of the name of the macro, followed by any arguments (optional), all separated by semicolons. |

Exceções: Failed to run macro

## Get active Excel worksheet

Retrieves an Excel document's active worksheet.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |

Produz: `SheetName` (Text value), `SheetIndex` (Numeric value)

Exceções: Failed to retrieve active worksheet

## Get all Excel worksheets

Retrieves all worksheet names of an Excel document.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |

Produz: `SheetNames` (List of Text values)

Exceções: Failed to retrieve all worksheet names

## Delete Excel worksheet

Deletes a specific worksheet from an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Delete worksheet with | N/A | Index, Name | Name | Whether to find the worksheet by name or index |
| Worksheet index | No | Numeric value |  | The Index number of the worksheet to delete. The numbering starts from 1, meaning that the index of the first worksheet is 1, the second is 2, and so on. |
| Worksheet name | No | Text value |  | The name of the worksheet to delete |

Exceções: Can't find worksheet; Failed to delete worksheet

## Rename Excel worksheet

Renames a specific worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |
| Rename worksheet with | N/A | Index, Name | Name | Specify whether to find the worksheet by name or index |
| Worksheet index | No | Numeric value |  | The index of the worksheet to rename. The numbering starts from 1, meaning that the index of the first worksheet is 1, the second is 2, and so on. |
| Worksheet name | No | Text value |  | The name of the worksheet to rename |
| Worksheet new name | No | Text value |  | The new name of the worksheet |

Exceções: Can't find worksheet; Failed to rename worksheet

## Copy Excel worksheet

Copies a worksheet from an Excel document and paste it to the Excel document of the same or different Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Copy worksheet with | N/A | Index, Name | Name | Specify whether to find the worksheet by name or index |
| Worksheet index | No | Numeric value |  | The index of the worksheet to copy. The numbering starts from 1, meaning that the index of the first worksheet is 1, the second is 2, and so on. |
| Worksheet name | No | Text value |  | The name of the worksheet to copy. |
| Target Excel instance | Νο | Excel instance |  | The Excel instance of the target file. This variable must be specified in a Launch Excel action. |
| Worksheet new name | No | Text value |  | The new name of the worksheet |
| Paste worksheet as | N/A | First worksheet, Last worksheet | First worksheet | Specify whether the copied Excel worksheet will be added before or after the existing worksheets |

Exceções: Failed to copy worksheet; Can't copy worksheet with this name

## Activate cell in Excel worksheet

Activate a cell in the active worksheet of an Excel instance, by providing column, row, and offset.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Activate | N/A | Absolutely specified cell, Relatively specified cell | Absolutely specified cell | Select whether to specify the cell to activate absolutely, or relatively, by using an offset distance being the number of cells between the currently activated reference cell and the actual cell acti… |
| Column | No | Text value |  | The numeric value or letter of the cell column. |
| Direction | N/A | Left, Right, Above, Below | Left | Select offset direction. Select where to look for the cell to activate based on the position of the currently active cell. |
| Offset from active cell | No | Numeric value |  | The distance in cells between the currently active cell and the desired cell. The numbering starts from 0. |
| Row | No | Numeric value |  | The numeric value of the cell row. The numbering starts from 1. |

Exceções: Failed to activate cell

## Select cells in Excel worksheet

Selects a range of cells in the active worksheet of an Excel instance. You have three options when it comes to retrieving a range of cells through Excel with the **Select cells in Excel worksheet** action. To begin you need a valid **Excel instance**, which you can create by using the **Launch Excel** action and providing the respective inputs. - To select a **range of cells** by explicitly providing the coordinates of the range, select the option **Range of cells** in the **Select** property an

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Select | N/A | Absolutely specified cell, Relatively specified cell | Absolutely specified cell | Specify whether to select an explicitly specified range of cells or a range of cells relative to the currently active cell. |
| X Axis Direction | N/A | Left, Right | Left | The X-axis offset direction. Where to look along the horizontal axis, based on currently activated cell's position. |
| Start column | No | Text value |  | The index or letter of the first column. |
| X Offset | No | Numeric value |  | The X-axis offset. |
| Start row | No | Numeric value |  | The first row number. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the last column. |
| Y Axis Direction | N/A | Above, Below | Above | The Y-axis offset direction. Where to look along the vertical axis, based on the position of the currently active cell. |
| End row | No | Numeric value |  | The last row number. The numbering starts from 1. |
| Y Offset | No | Numeric value |  | The Y-axis offset. |

Exceções: Failed to select cells

## Get selected cell range from Excel worksheet

Retrieve the selected range of cells in a structure consisting of first column, first row, last column, and last row.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |

Produz: `FirstColumnIndex` (Numeric value), `FirstRowIndex` (Numeric value), `LastColumnIndex` (Numeric value), `LastRowIndex` (Numeric value)

Exceções: Failed to retrieve the selected range of cells

## Copy cells from Excel worksheet

Copies a range of cells from the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Copy mode | N/A | Single Cell's Values, Values from a Range of Cells, Values from Selection | Single Cell's Values | Specify whether to copy a single cell, a range of cells or the current selection of cells |
| Start column | No | Text value |  | The index or letter of the first column |
| Start row | No | Numeric value |  | The index of the first row |
| End column | No | Text value |  | The index or letter of the last column |
| End row | No | Numeric value |  | The index of the last row |

Exceções: Failed to copy cells

## Paste cells to Excel worksheet

Pastes a range of cells to the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |
| Paste mode | N/A | On specified cell, On currently active cell | On specified cell | Specify whether to paste on a specified cell or the currently active cell |
| Column | No | Text value |  | The index or letter of the cell column |
| Row | No | Numeric value |  | The row number |

Exceções: Failed to paste cells

## Delete from Excel worksheet

Deletes a cell or a range of cells from the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Retrieve | N/A | The value of a single cell, Values from a range of cells | The value of a single cell | Whether to delete a single cell or a table from a range of cells |
| Start column | No | Text value |  | The cell column (single cell's value) or first column as a numeric value or a letter |
| Start row | No | Numeric value |  | The cell row (single cell's value) or first row number |
| End column | No | Text value |  | The last column as a numeric value or a letter |
| End row | No | Numeric value |  | The last row number |
| Shift direction | N/A | Left, Up | Left | The shift direction |

Exceções: Failed to delete cells

## Insert row to Excel worksheet

Inserts a row above a selected row of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Row index | No | Numeric value |  | The index of the row to add a new row above. The numbering starts from 1. |

Exceções: Can't find row; Failed to insert row

## Delete row from Excel worksheet

Deletes a selected row from an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance. This variable must have been previously specified in a Launch Excel action. |
| Delete row | No | Numeric value |  | The Index number of the row to delete. The numbering starts from 1. |

Exceções: Can't find row; Failed to delete row

## Insert column to Excel worksheet

Inserts a column to the left of a selected column of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Column | No | Text value |  | The column's index number or letter. A new column will appear on the left side of the column indicated. |

Exceções: Can't find column; Failed to insert column

## Delete column from Excel worksheet

Deletes a selected column from an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Delete column | No | Text value |  | The index number or letter of the column to delete. |

Exceções: Can't find column; Failed to delete column

## Find and replace cells in Excel worksheet

Finds text and replaces it with another in the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Search mode | N/A | Find, Find and replace | Find | The mode to search with |
| All matches | N/A | Boolean value | False | Whether to find/replace text in all the matching cells found or in the first matching cell only |
| Text to find | No | Text value |  | The text to find in the worksheet |
| Text to replace with | No | Text value |  | The text used to replace the matching cells |
| Match case | N/A | Boolean value | False | Whether to search for case-sensitive data |
| Match entire cell contents | N/A | Boolean value | False | Whether to search for cells that contain just the specified text |
| Search by | N/A | Rows, Columns | Rows | The order in which to search for the text |

Produz: `FoundColumnIndex` (Numeric value), `FoundRowIndex` (Numeric value), `Cells` (Datatable)

Exceções: Failed to find and/or replace text

## Get first free row on column from Excel worksheet

Retrieve the first free row, given the column of the active worksheet.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |
| Column | No | Text value |  | The index or letter that identifies the column. Column numbering starts from index 1. |

Produz: `FirstFreeRowOnColumn` (Numeric value)

Exceções: Failed to retrieve first free row

## Read formula from Excel

Reads the formula inside a cell in Excel.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Retrieve | N/A | The formula of a single cell, The formula of a named cell | The formula of a single cell | Specify whether to retrieve the formula from a specified cell or a named cell |
| Start column | No | Text value |  | The cell column (single cell's value) or first column as a numeric value or a letter |
| Start row | No | Numeric value |  | The cell row (single cell's value) or first row number |
| Name | No | Text value |  | The name of cells |

Produz: `CellFormula` (Text value)

Exceções: Failed to read the formula from cell

## Get table range from Excel worksheet

Retrieves the range of a table in the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Table name | No | Text value |  | Specify the name of the table in Excel. |
| Is pivot | N/A | Boolean value | False | Determine whether the specified table is a pivot table. |

Produz: `FirstColumnIndex` (Numeric value), `FirstRowIndex` (Numeric value), `LastColumnIndex` (Numeric value), `LastRowIndex` (Numeric value)

Exceções: Failed to get the range from table

## Auto fill cells in Excel worksheet

Auto fills a range with data, based on the data of another range, in the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Ranges format | N/A | Named cells, Specific ranges | Named cells | Specify how the ranges are referenced, either using named cells or absolute column/row indexes |
| Source cells name | No | Text value |  | Name representing the source range for auto filling |
| Destination cells name | No | Text value |  | Name representing the destination range to auto fill. The source range should begin from the same cell and should be included in the destination range |
| Start column | No | Text value |  | The index or letter of the first column of both ranges |
| Start row | No | Numeric value |  | The first row number of both ranges. The numbering starts from 1 |
| Source end column | No | Text value |  | The index or letter of the last column of the source range |
| Source end row | No | Numeric value |  | The last row number of the source range. The numbering starts from 1 |
| Destination end column | No | Text value |  | The index or letter of the last column of the destination range |
| Destination end row | No | Numeric value |  | The last row number of the destination range. The numbering starts from 1 |

Exceções: Failed to auto fill cells

## Append cells in Excel worksheet

Appends a range of cells to the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Append mode | N/A | To active sheet, To named cells | To active sheet | Specify whether to append to a sheet or range of named cells |
| Name | No | Text value |  | The name of the range of cells |
| First row has headers | N/A | Boolean value | False | Indicates that the first row of the destination contains column headers |
| Starting column | Yes | Text value |  | The starting column number or letter, where the data is appended beginning from the destination's first empty row. If the field is left empty, the first column of the specified destination is used in… |
| Starting column header | Yes | Text value |  | The header of the starting column, where the data is appended beginning from the destination's first empty row. If the field is left empty, the first column of the specified destination is used inste… |

Exceções: Failed to append cells

## Lookup range in Excel worksheet

Finds and returns the result of Excel's LOOKUP function.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Lookup value | No | Text value |  | The value to lookup in the specified range of cells. |
| Ranges format | N/A | Named cells, Specific ranges | Named cells | Specify how the ranges are referenced, either using named cells or absolute column/row indexes. |
| Cells name | No | Text value |  | The name of the cells range to search for the lookup value. |
| Start column | No | Text value |  | The index or letter of the first column of the range to search for the lookup value. |
| Start row | No | Numeric value |  | The first row number of the range to search for the lookup value. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the last column of the range to search for the lookup value. |
| End row | No | Numeric value |  | The last row number of the range to search for the lookup value. The numbering starts from 1. |
| Array form | N/A | Boolean value | False | The array form of LOOKUP looks in the first row or column of an array for the specified value and returns a value from the same position in the last row or column of the array. Use this form of LOOKU… |
| Cells name of results source | Yes | Text value |  | The name of the cells range from which the matching value is returned. |
| Start column of results source | No | Text value |  | The index or letter of the first column of the range from which the matching value is returned. |
| Start row of results source | No | Numeric value |  | The first row number of the range from which the matching value is returned. The numbering starts from 1. |
| End column of results source | No | Text value |  | The index or letter of the last column of the range from which the matching value is returned. |
| End row of results source | No | Numeric value |  | The last row number of the range from which the matching value is returned. The numbering starts from 1. |

Produz: `LookupResult` (Text value)

Exceções: Failed to lookup

## Set color of cells in Excel worksheet

Fills the background of the selected cells with the specified color, in the active worksheet of an Excel instance. You can define the color by entering a hexadecimal code, or you can choose from a selection of predefined color names provided in the list. Selecting the 'Transparent' option leaves the cells without any color fill.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must be specified in a Launch Excel action. |
| Set color of | N/A | Single cell, Range of cells, Named cells | Single cell | Specify whether to set the background color of a single cell, a range of cells, or named cells. |
| Start column | No | Text value |  | The index or letter of the cell column or range's first column. |
| Start row | No | Numeric value |  | The cell row or the range's first row number. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the range's last column. |
| End row | No | Numeric value |  | The range's last row number. The numbering starts from 1. |
| Cells name | No | Text value |  | Name representing the range that is filled with the specified color. |
| Color format | N/A | Name, Hexadecimal value | Name | Select whether to specify a color by its name or its hexadecimal value. |
| Color name | No | Text value |  | Select one of the system defined colors. |
| Color hexadecimal value | No | Text value |  | Specify the hexadecimal (RGB) value of the color. |

Exceções: Failed to set color

## Launch Excel

Launches a new Excel instance or opens an Excel document.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Launch Excel | N/A | With a blank document, and open the following document | With a blank document | Specify whether to open a New Excel document, or an existing document |
| Document path | No | File |  | The full path of the existing Excel document to open |
| Make instance visible | N/A | Boolean value | True | Specify whether to make the Excel window visible or hidden |
| Nest under a new Excel process | N/A | Boolean value | False | Specify whether the Excel spreadsheet should be under a unique Excel process. Macros and add-ins from other spreadsheets won't be accessible. |
| Password | Yes | Direct encrypted input or Text value |  | The password on the Excel document, if it's password protected |
| Open as ReadOnly | N/A | Boolean value | False | Specify whether to open the stored document in read-only mode or not |
| Load add-ins and macros | N/A | Boolean value | False | Specify whether to load add-ins and macros into the new Excel instance |

Produz: `ExcelInstance` (Excel instance)

Exceções: Failed to launch Excel; Failed to open Excel document

## Attach to running Excel

Attaches to an Excel document that's already open.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Document name | No | File |  | The name or the path of the Excel document to attach to |

Produz: `ExcelInstance` (Excel instance)

Exceções: Specified Excel document not found; Failed to attach to Excel document

## Read from Excel worksheet

Reads the value of a cell or a range of cells from the active worksheet of an Excel instance. The “Get cell(s) contents as” parameter determines how the value from an Excel cell is interpreted and returned in Power Automate for desktop. You can choose from the following options: - **Typed values**: Interprets the cell’s data type (for example, DateTime, numeric, Boolean) and returns the value using the same type. This option ensures consistency with how Excel internally stores the data. - **Plai

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Retrieve | N/A | The value of a single cell, Values from a range of cells, Values from selection… | The value of a single cell | Whether to retrieve the value of a single cell, a table from a range of cells or the entire worksheet |
| Start column | No | Text value |  | The cell column (single cell's value) or first column as a numeric value or a letter |
| Start row | No | Numeric value |  | The cell row (single cell's Value) or first row number |
| End column | No | Text value |  | The last column as a numeric value or a letter |
| End row | No | Numeric value |  | The last row number |
| Get cell(s) contents as | N/A | Typed values,Plain text,Formatted text values | Typed values | Specify whether to retrieve the content of the cells as the closest matching type, such as Date Time for dates or Numeric for numbers, purely as text, or as formatted cell text. |
| First line of range contains column names | N/A | Boolean value | False | Specify whether to consider the first row as column names. In this case, the names won't be read as data into the table and later actions can search the data by column names. |

Produz: `ExcelData` (General value), `ExcelData` (Datatable)

Exceções: Failed to read cell values

## Get active cell on Excel worksheet

Get the active cell in the active worksheet of the Excel document.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |

Produz: `ActiveCellColumnIndex` (Numeric value), `ActiveCellRowIndex` (Numeric value)

Exceções: Failed to get active cell

## Save Excel

Saves a previously launched Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to save. This variable must have been previously specified in a Launch Excel action. |
| Save mode | N/A | Save document, Save document as | Save document | How to save the document of this instance |
| Document format | N/A | Default (From Extension), Excel Workbook (.xlsx), Excel Workbook Macro Enabled … | Default (From Extension) | The format to save the document as |
| Document path | No | File |  | The full path to save the document as |

Exceções: Failed to save Excel document

## Write to Excel worksheet

Writes a value into a cell or a range of cells of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Value to write | No | General value |  | Enter the text, number, or variable to insert. If the variable contains a table, it will fill in cells to the right and below, writing over other cell data if need be and a list will fill in cells be… |
| Write mode | N/A | On specified cell, On currently active cell | On specified cell | Whether to write into a specified cell or the currently active cell |
| Column | No | Text value |  | The column number or letter for the cell to write to |
| Row | No | Numeric value |  | The row of the cell to write to. The numbering starts from 1, meaning that the index of the first worksheet is 1, the second is 2, and so on. |

Exceções: Failed to write value to Excel

## Close Excel

Closes an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to close. This variable must have been previously specified in a Launch Excel action. |
| Before closing Excel | N/A | Do not save document, Save document, Save document as | Don't save document | Whether and how to save the document of this instance before closing that instance |
| Document format | N/A | Default (From Extension), Excel Workbook (.xlsx), Excel Workbook Macro Enabled … | Default (From Extension) | The format of the document |
| Document path | No | File |  | The full path of the document |

Exceções: Failed to save Excel document; Failed to close Excel instance

## Set active Excel worksheet

Activates a specific worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |
| Activate worksheet with | N/A | Index, Name | Name | Specify whether to find the worksheet by name or index |
| Worksheet index | No | Numeric value |  | The index number of the worksheet to activate. The numbering starts from 1, meaning that the index of the first worksheet is 1, the second is 2, and so on. |
| Worksheet name | No | Text value |  | The name of the worksheet to activate |

Exceções: Can't find worksheet; Failed to activate worksheet

## Add new worksheet

Adds a new worksheet to the document of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify the Excel instance. This variable must have been previously specified in a Launch Excel action. |
| New worksheet name | No | Text value |  | Specify the name of the new worksheet |
| Add worksheet as | N/A | First worksheet, Last worksheet | First worksheet | Specify whether the new Excel worksheet will be added before or after the existing worksheets |

Exceções: A worksheet with the same name already exists; Failed to add worksheet

## Get first free column/row from Excel worksheet

Retrieves the first free column and/or row of the active worksheet. This is useful for adding new data into a worksheet that already has data in it.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | Specify The Excel instance. This variable must have been previously specified in a Launch Excel action. |

Produz: `FirstFreeColumn` (Numeric value), `FirstFreeRow` (Numeric value)

Exceções: Failed to retrieve first free column/row

## Get column name on Excel worksheet

Gets the name of the column.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Column number | No | Numeric value |  | The column number |

Produz: `ColumnName` (Text value)

## Clear cells in Excel worksheet

Clears a range of cells or a named cell in the active worksheet of an Excel instance.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a **Launch Excel** action. |
| Clear | N/A | Range of cells, Range of cells relative to active cell, Named cells, Single cell | Range of cells | Specify whether to select an explicitly specified range of cells, a range of cells relative to the currently active cell, named cells, or a single cell. |
| X Axis Direction | N/A | Left, Right | Left | The X-axis offset direction. Where to look along the horizontal axis, based on currently activated cell's position. |
| Start column | No | Text value |  | The index or letter of the first column. |
| X Offset | No | Numeric value |  | The X-axis offset. |
| Start row | No | Numeric value |  | The first row number. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the last column. |
| Y Axis Direction | N/A | Above, Below | Above | The Y-axis offset direction. Where to look along the vertical axis, based on the position of the currently active cell. |
| End row | No | Numeric value |  | The last row number. The numbering starts from 1. |
| Y Offset | No | Numeric value |  | The Y-axis offset. |
| Name | No | Text value |  | The name of cells. |
| Column | No | Text value |  | The index or letter of the column. |
| Row | No | Numeric value |  | The row number. Enumeration starts from 1. |

Produz: `Failed to clear cells` (Indicates a problem occurred while tryi…)

## Sort cells in Excel worksheet

_Sem descrição na fonte._

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Sort column in | N/A | Active sheet, Table, Range | Active sheet | Specify whether the column to be sorted is part of a table, a specified range, either by name or absolute coordinates or if it's part of the general active worksheet. |
| Table name | No | Text value |  | The name of the table. |
| Range | N/A | Named cells, Specific range | Named cells | Specify the range to be sorted, either using named cell or absolute column and row index. |
| Cells name | No | Text value |  | Name representing the range. |
| Start column | No | Text value |  | The index or letter of the first column. |
| Start row | No | Numeric value |  | The first row number. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the last column. |
| End row | No | Numeric value |  | The last row number. The numbering starts from 1. |
| Sort by | Yes | Sorting rules as defined by the user | N/A | Sorting rules to apply. |
| First row is header | Yes | Boolean value |  | Indicates that the first row of the worksheet is a header. |

Exceções: Failed to sort cells in worksheet

## Filter cells in Excel worksheet

The **Filter cells in Excel worksheet** allows makers to create and apply a filter in the active sheet, table, or range on the values of a specified column. To filter multiple columns in an active sheet/table/range, multiple **Filter cells in Excel worksheet** actions must be used, each one applying the respective filter. >[!IMPORTANT] >To apply multiple filters in a specific active sheet/table/range, make sure that all **Filter cells in Excel worksheet** actions used target the same source (act

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Filter column in | N/A | Active sheet, Table, Range | Active sheet | Specify whether the column to be filtered is part of a table, a specified range, either by name or absolute coordinates or if it's part of the general active worksheet |
| Table name | No | Text value |  | The name of the table. |
| Range | N/A | Named cells, Specific range | Named cells | Specify the range to be filtered, either using named cell or absolute column/row index |
| Cells name | No | Text value |  | Name representing the range |
| Start column | No | Text value |  | The index or letter of the first column. |
| Start row | No | Numeric value |  | The first row number. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the last column. |
| End row | No | Numeric value |  | The last row number. The numbering starts from 1. |
| Column to filter | No | Text value |  | Name or index of the column to be filtered. If the column is part of a table use the header name. |
| Filters to apply | Yes | Filtering rules as defined by the user | N/A | Filtering rules applied to the defined column |

Exceções: Failed to apply filter on cells in worksheet

## Clear filters in Excel worksheet

_Sem descrição na fonte._

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Clear filters in | N/A | Active sheet, Table | Active sheet | Specify whether to clear filters from the entire active worksheet or from a specific table. |
| Table name | No | Text value |  | The name of the table. |
| Clear filters from specific column | Yes | Boolean value |  | Clear filters from specific column. |
| Clear filter in column | No | Text value |  | The column name to clear applied filter. |

Exceções: Failed to clear filter on cells in worksheet

## Get empty cell

_Sem descrição na fonte._

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Excel instance | No | Excel instance |  | The Excel instance to work with. This variable must have been previously specified in a Launch Excel action. |
| Operation | N/A | First empty cell, First empty cell in column, First empty cell in row, All empt… | First empty cell | Specify whether to search for the first empty cell, the first empty cell on column, the first empty cell on row, or all empty cells inside a specific range. |
| Search direction | N/A | By row, By column | By row | Specify whether to search by rows or columns to find the first empty cell inside a specific range. |
| Search in | N/A | Named cells, Specific range | Named cells | Search for empty cell in a named cell or a range defined by start column/row and end column/row. |
| Cells name | No | Text value |  | Name representing the range. |
| Column | No | Text value |  | Column. |
| Row | No | Numeric value |  | Row. |
| Start column | No | Text value |  | The index or letter of the first column. |
| Start row | No | Numeric value |  | The first row number. The numbering starts from 1. |
| End column | No | Text value |  | The index or letter of the last column. |
| End row | No | Numeric value |  | The last row number. The numbering starts from 1. |

Produz: `EmptyCellColumnIndex` (Numeric value), `EmptyCellRowIndex` (Numeric value), `EmptyCells` (Datatable)

Exceções: Get empty cells failed
