# Excel Online (Business)

Fonte: https://learn.microsoft.com/en-us/connectors/excelonlinebusiness/

Ações: 16. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Add a key column to a table

Add a key column to an Excel table. The new column will be appended to the right.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Key Column | idColumn |  | string | Provide the key column name. |

## Add a row into a table

Add a new row into the Excel table.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Row | item | True | dynamic | Row to add into the specified Excel table. |
| DateTime Format | dateTimeFormat |  | string | DateTime Format. |

Retorna: The outputs of this operation are dynamic.

## Add a row into a table [DEPRECATED]

This action has been deprecated. Please use Add a row into a table instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Row | item | True | dynamic | Row to insert into the specified Excel table. |

## Create table

Create a new table in the Excel workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table name | TableName |  | string | Enter the Excel table name. |
| Table range | Range | True | string | Enter the table address using A1 notation. |
| Columns names | ColumnsNames |  | string | Enter the columns names separated by ';' or ','. |

Retorna: Table metadata Body TableMetadata

## Create worksheet

Create a new worksheet in the Excel workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Name | name |  | string | Worksheet name. |

Retorna: Body WorksheetMetadata

## Delete a row

Delete a row using a key column.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Key Column | idColumn | True | string | Select a column from the drop-down. |
| Key Value | id | True | string | Enter the key value. |

## Get a comment present in a workbook

Get a comment present in a workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source |  | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Comment Id | commentid | True | string | Provide a comment Id . |

Retorna: Details about a comment Body Comment

## Get a row

Get a row using a key column.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Key Column | idColumn | True | string | Select a column from the drop-down. |
| Key Value | id | True | string | Enter the key value. |
| DateTime Format | dateTimeFormat |  | string | DateTime Format. |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | A boolean whether to extract sensitivity label Id for associated artefact. |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: The outputs of this operation are dynamic.

## Get tables

Get a list of tables in the Excel workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | A boolean whether to extract sensitivity label Id for associated artefact. |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: `value` (array of object), `Id` (string), `Name` (string), `Show banded columns` (boolean), `Highlight first column` (boolean), `Highlight last column` (boolean), `Show banded rows` (boolean), `Show filter button` (boolean), `Show headers` (boolean), `Show totals` (boolean), `Style` (string), `sensitivityLabelInfo` (array of SensitivityLabelMeta…)

## Get worksheets

Get a list of worksheets in the Excel workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | A boolean whether to extract sensitivity label Id for associated artefact. |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: `value` (array of WorksheetMetadata), `sensitivityLabelInfo` (array of SensitivityLabelMeta…)

## List all comments present in a workbook

List all comments present in a workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source |  | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Ask user to select a document library from the drop-down. |
| File | file | True | string | Ask user to select an Excel file through File Browse. |

Retorna: Details about a comment Body CommentsList

## List rows present in a table

List rows present in a table.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned. |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Skip Count | $skip |  | integer | The number of entries to skip (default = 0). |
| Select Query | $select |  | string | Comma-separated list of columns to retrieve (first 500 by default). |
| DateTime Format | dateTimeFormat |  | string | DateTime Format. |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | A boolean whether to extract sensitivity label Id for associated artefact. |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: The outputs of this operation are dynamic.

## Reply to a comment present in a workbook

Reply to a comment present in a workbook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source |  | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Ask user to select a document library from the drop-down. |
| File | file | True | string | Ask user to select an Excel file through File Browse. |
| Comment Id | commentid | True | string | Provide a comment Id . |
| content | content |  | string | The content of the comment. |
| contentType | contentType |  | string | The content type of the comment. |

Retorna: Details about a comment Body Comment

## Run script

Runs an Office Script against an Excel workbook. Use this action when the script is saved in the default location.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Script | scriptId | True | string | Select the Office Script you want to run from the drop-down. |
| ScriptParameters | ScriptParameters | True | dynamic | Provide the Office Script's parameters. |

Retorna: The outputs of this operation are dynamic.

## Run script from SharePoint library

Runs an Office Script against an Excel workbook. Use this action when the script is saved outside of the default location.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Workbook Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Workbook Library | drive | True | string | Select a document library from the drop-down. |
| Workbook | file | True | string | Select an Excel workbook through File Browse. |
| Script Location | scriptSource | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Script Library | scriptDrive | True | string | Select the SharePoint library of your Office Script file (.osts) from the drop-down. |
| Script | scriptId | True | string | Select an Office Script file (.osts) in a SharePoint library from the drop-down. |
| ScriptParameters | ScriptParameters | True | dynamic | Provide parameters for the Office Script. |

Retorna: The outputs of this operation are dynamic.

## Update a row

Update a row using a key column. The input value will overwrite the specified cells and columns left blank will not be updated. In order to append (instead of overwrite) a value, use the "Get a row" action to retrieve the content first.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (the colons are r… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select an Excel file through File Browse. |
| Table | table | True | string | Select a table from the drop-down. |
| Key Column | idColumn | True | string | Select a column from the drop-down. |
| Key Value | id | True | string | Enter the key value. |
| Provide the item properties | item | True | dynamic | Provide the item properties. |
| DateTime Format | dateTimeFormat |  | string | DateTime Format. |

Retorna: The outputs of this operation are dynamic.
