# Microsoft Dataverse

Fonte: https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/

Ações: 29. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Add a new row

This action allows you to add a new row in the selected Microsoft Dataverse table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Table name | entityName | True | string | Choose a table |
|  |  |  | object |  |

Retorna: response object

## Add a new row to selected environment

Create a new row in a table in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row Item | item | True | dynamic | Row to create |

Retorna: The outputs of this operation are dynamic.

## Delete a row

This action allows you to delete a row from a Microsoft Dataverse table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Partition Id | partitionId |  | string | An option to specify the partitionId while deleting row for NoSQL tables |

## Delete a row from selected environment

Delete a row from a table in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Partition Id | partitionId |  | string | An option to specify the partitionId while deleting row for NoSQL tables |

## Download a file or an image

This action allows you to download a file or an image content from a Microsoft Dataverse table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Column name | fileImageFieldName | True | string | Choose a column |
| Image size | size |  | string | Enter 'full' for entire image if enabled (default = thumbnail) |

Retorna: The content of the file or image File or image content binary

## Download a file or an image from selected environment

Retrieve file or image data from a row in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Column name | fileImageFieldName | True | string | Choose a column |
| Image size | size |  | string | Enter 'full' for entire image if enabled (default = thumbnail) |

Retorna: The content of the file or image File or image content binary

## Get a row by ID

This action allows you to get the row that matches an ID in a Microsoft Dataverse table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Select columns | $select |  | string | Enter a comma-separated list of column unique names to limit which columns are listed |
| Expand Query | $expand |  | string | Enter an Odata style expand query to list related rows |
| Partition Id | partitionId |  | string | An option to specify the partitionId while retrieving data for NoSQL tables |

Retorna: response object

## Get a row by ID from selected environment

Get a row from a table in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Environment | organization | True | string | Choose an environment |
| Extract Sensitivity Label | MSCRM.IncludeMipSensitivityLabel |  | boolean | Select if you want to fetch Sensitivity Label ID |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Select columns | $select |  | string | Enter a comma-separated list of column unique names to limit which columns are listed |
| Expand Query | $expand |  | string | Enter an Odata style expand query to list related rows |
| Partition Id | partitionId |  | string | An option to specify the partitionId while retrieving data for NoSQL tables |

Retorna: The outputs of this operation are dynamic.

## List rows

This action allows you to list the rows in a Microsoft Dataverse table that match the selected options. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Table name | entityName | True | string | Choose a table |
| Select columns | $select |  | string | Enter a comma-separated list of column unique names to limit which columns are listed |
| Filter rows | $filter |  | string | Enter an OData style filter expression to limit which rows are listed |
| Sort By | $orderby |  | string | Columns to sort by in OData orderBy style (excluding lookups) |
| Expand Query | $expand |  | string | Enter an Odata style expand query to list related rows |
| Fetch Xml Query | fetchXml |  | string | Enter a Fetch XML query for advanced customization |
| Row count | $top |  | integer | Enter the number of rows to be listed (default = 5000) |
| Skip token | $skiptoken |  | string | Enter the skip token obtained from a previous run to list rows from the next page |
| Partition ID | partitionId |  | string | An option to specify the partitionId while retrieving data for NoSQL tables |

Retorna: List of tables Body EntityItemList

## List rows from selected environment

List rows from a table in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Environment | organization | True | string | Choose an environment |
| Extract Sensitivity Label | MSCRM.IncludeMipSensitivityLabel |  | boolean | Select if you want to fetch Sensitivity Label ID |
| Table name | entityName | True | string | Choose a table |
| Select columns | $select |  | string | Enter a comma-separated list of column unique names to limit which columns are listed |
| Filter rows | $filter |  | string | Enter an OData style filter expression to limit which rows are listed |
| Sort By | $orderby |  | string | Columns to sort by in OData orderBy style (excluding lookups) |
| Expand Query | $expand |  | string | Enter an Odata style expand query to list related rows |
| Fetch Xml Query | fetchXml |  | string | Enter a Fetch XML query for advanced customization |
| Row count | $top |  | integer | Enter rows to list. The default is 2000. Enable paging in settings for more rows. |
| Skip token | $skiptoken |  | string | Enter the skip token obtained from a previous run to list rows from the next page |
| Partition ID | partitionId |  | string | An option to specify the partitionId while retrieving data for NoSQL tables |

Retorna: The outputs of this operation are dynamic.

## Microsoft Dataverse MCP Server (Preview)

Provides Remote MCP Server access to Dataverse

## Microsoft Dataverse MCP Server (Preview) (Preview)

Provides Remote MCP Server access to Dataverse with preview tools

## Perform a background operation (preview)

This action allows you to perform Microsoft Dataverse operations in the background using Custom APIs that are not classified as functions. The list of APIs listed in the dropdown menu are only compatible APIs with this action.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Dynamic Items | item | True | dynamic | Dynamic Items |
| Catalog | catalog | True | string | Choose a catalog to filter tables and actions. |
| Category | category | True | string | Choose a category to filter tables and actions. |
| Action name | actionName | True | string | Choose an action. |

Retorna: The action response object which includes background operation state code and status code. Body WebhookNotificationContentForPerformBackgroundOperation

## Perform a bound action

This action allows you to perform Microsoft Dataverse actions associated with a selected table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Table name | entityName | True | string | Choose a table |
| Action Name | actionName | True | string | Choose an action |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
|  |  |  | object |  |

Retorna: response object

## Perform a bound action in selected environment

Run a Dataverse action bound to a table in a Power Platform environment, including custom actions.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Action Name | actionName | True | string | Choose an action |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Action parameters | item |  | dynamic | Action parameters |

Retorna: The outputs of this operation are dynamic.

## Perform a changeset request

This action allows you to perform a group of Microsoft Dataverse connector operations as a single transaction. If one of the operations fails, all the successful actions are rolled back. This connector was formerly known as Common Data Service (current environment).

## Perform an unbound action

This action allows you to perform Microsoft Dataverse actions available in the environment that are not associated with any table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Action Name | actionName | True | string | Choose an action |
|  |  |  | object |  |

Retorna: response object

## Perform an unbound action in selected environment

Run a global Dataverse action in a Power Platform environment, including custom actions.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Action Name | actionName | True | string | Choose an action |
| Action parameters | item |  | dynamic | Action parameters |

Retorna: The outputs of this operation are dynamic.

## Relate rows

This action allows you to link a row in one Microsoft Dataverse table to another if the tables have a one-to-many or many-to-many relationship. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Relationship | associationEntityRelationship | True | string | Choose relationship type |
| Relate with | @odata.id | True | string | Enter the row URL using OData ID from a previous step or typing the full URL (eg. https://org0.crm.dynamics.com/api/data/v9.0/faxes(3ce6c728-3c8a-4b55-a4ee-a251b253c3ee) |

## Relate rows in selected environment

Associate individual rows in tables that have a one-to-many or many-to-many relationship in the same Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Relationship | associationEntityRelationship | True | string | Choose relationship type |
| Relate with | @odata.id | True | string | Enter the row URL using OData ID from a previous step or typing the full URL (eg. https://org0.crm.dynamics.com/api/data/v9.0/faxes(3ce6c728-3c8a-4b55-a4ee-a251b253c3ee) |

## Search rows (preview)

This action allows you to search a Microsoft Dataverse environment using Relevance Search, and returns the rows that match the search term most closely. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Search term | search | True | string | Enter a search term, eg. Contoso. Searches modifiers like boolean operators, wildcards, fuzzy search, proximity search etc. require the search type full |
| Search type | searchtype |  | string | Enter whether simple or full search syntax should be used (default is simple) |
| Search mode | searchmode |  | string | Enter whether any or all of the search terms must be matched (default is any) |
| Row count | top |  | integer | Enter the number of search results to be listed (default = 50) |
| Row filter | filter |  | string | Enter an Odata style filter expression to narrow the search |
| Table filter | entities |  | array of string | Enter a comma-separated list of tables to be searched (default is all tables) |
| Sort by | orderby |  | array of string | Enter a comma-separated list of column unique names followed by asc or desc |
| Facet query | facets |  | array of string | Enter a comma-separated list of facet queries to narrow the search |
| Skip rows | skip |  | integer | Enter the number of search results to be skipped |
| Return row count | returntotalrecordcount |  | boolean | Choose an option |

Retorna: The search output. Body SearchOutput

## Unrelate rows

This action allows you to remove the link between a row in one Microsoft Dataverse table to another if the tables have a one-to-many or many-to-many relationship. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Relationship | associationEntityRelationship | True | string | Choose relationship type |
| Unrelate with | $id | True | string | Enter the row URL using OData ID from a previous step or typing the full URL (eg. https://org0.crm.dynamics.com/api/data/v9.0/faxes(3ce6c728-3c8a-4b55-a4ee-a251b253c3ee) |

## Unrelate rows in selected environment

Remove the association between individual rows in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Relationship | associationEntityRelationship | True | string | Choose relationship type |
| Unrelate with | $id | True | string | Enter the row URL using OData ID from a previous step or typing the full URL (eg. https://org0.crm.dynamics.com/api/data/v9.0/faxes(3ce6c728-3c8a-4b55-a4ee-a251b253c3ee) |

## Update a row

This action allows you to modify any selected row in a Microsoft Dataverse table. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
|  |  |  | object |  |

Retorna: response object

## Update a row in selected environment

Update a row in a table in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Row Item | item | True | dynamic | Row to update |

Retorna: The outputs of this operation are dynamic.

## Upload a file or an image

This action allows you to upload a file or an image content to a Microsoft Dataverse table with a compatible column type. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Column name | fileImageFieldName | True | string | Choose a column |
| Content | item | True | binary | Add file or image content |
| Content name | x-ms-file-name | True | string | Enter a name for the file or image |

## Upload a file or an image to selected environment

Update file or image content in a row in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Column name | fileImageFieldName | True | string | Choose a column |
| Content | item | True | binary | Add file or image content |
| Content name | x-ms-file-name | True | string | Enter a name for the file or image |

## Upsert a row

This action allows you to modify any selected row in a Microsoft Dataverse table, or adds a new row if it doesn’t exist. This connector was formerly known as Common Data Service (current environment).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
|  |  |  | object |  |

Retorna: response object

## Upsert a row in selected environment

Update or add (upsert) a row in a table in a Power Platform environment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Return Full Metadata | x-ms-odata-metadata-full |  | boolean | The header parameter to customer to opt-in returning full odata metadata in response. |
| Environment | organization | True | string | Choose an environment |
| Table name | entityName | True | string | Choose a table |
| Row ID | recordId | True | string | Enter the row's globally unique identifier (GUID) |
| Row Item | item | True | dynamic | Row to update |

Retorna: The outputs of this operation are dynamic.
