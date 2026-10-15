# SharePoint

Fonte: https://learn.microsoft.com/en-us/connectors/sharepointonline/

Ações: 56. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Add attachment

Adds a new attachment to the specified list item.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List Name | table | True | string | SharePoint list name. |
| Id | itemId | True | integer | Id of the list item to attach the file to. |
| File Name | displayName | True | string | File name. |
| File Content | body | True | binary | Content of the file. |

Retorna: SharePoint list item attachment Body SPListItemAttachment

## Agreements Solution - Generate document within Agreements Solution workspace

Use this action to create documents based on modern templates in a Agreements Solution workspace. This is behind a payment wall currently in planning (either license or PayG).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Agreements Solution Workspace | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Agreements Solution Template | template | True | string | Agreements Solution template. |
| Fields | item | True | dynamic | Document placeholder values. |
| File Name | documentName |  | string | Document file name. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Approve hub site join request

Approve hub site join request. This will return an approval token that can be used to complete the join request using the join hub site action.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Hub Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Requesting Site Id | joiningSiteId | True | string | Id of the requesting site. |

Retorna: Result object of ApproveHubSiteJoin action Body ApproveHubSiteJoinResponse

## Cancel hub site join request

Cancel hub join request. If applicable, you should specify the same Approval Correlation Id as used in the "Set hub site join status to pending" action.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Requesting Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Approval Correlation Id | approvalCorrelationId |  | string | Approval correlation identifier for this request. |

## Check if the scheduled version of the item is published [DEPRECATED]

Returns the result in the output variable IsFilePublished.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | SharePoint library name. |
| Item ID | id | True | integer | Unique identifier of the file. |
| Scheduled Version | scheduledVersion | True | string | Version of file that was scheduled for publish. |

Retorna: Output object of the CheckIfFileIsPublished endpoint on the SPO Connector shim Body PublishedResult

## Check in file

Check in a checked out file in a document library, which makes the version of the document available to others.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | SharePoint library name. |
| Id | id | True | integer | Id of the list item the file is attached to. |
| Comments | comment | True | string | Type comments describing what has changed in this version |
| Check in type | checkinType | True | integer | Select the type of version you would like to check in |

## Check out file

Check out a file in a document library to prevent others from editing the document, and your changes from being visible until the documented is checked in.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | SharePoint library name. |
| Id | id | True | integer | Id of the list item the file is attached to. |

## Copy file

Copies a file. Works in a similar way to the "Copy to" command in SharePoint libraries. Returns information about the new file after copy.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Current Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File to Copy | sourceFileId | True | string | File Identifier |
| Destination Site Address | destinationDataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Destination Folder | destinationFolderPath | True | string | Destination Folder |
| If another file is already there | nameConflictBehavior | True | integer | Pick one of the options available |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Copy file (deprecated)

Copies a file to a SharePoint site.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Source File Path | source | True | string | Path to the source file. |
| Destination File Path | destination | True | string | Path to the destination file. |
| Overwrite Flag | overwrite |  | boolean | Whether or not to overwrite the destination file if it exists. |

Retorna: Blob metadata Body BlobMetadata

## Copy folder

Copies a folder. Works in a similar way to the "Copy to" command in SharePoint libraries. Returns information about the new folder after copy.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Current Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Folder to Copy | sourceFolderId | True | string | File Identifier |
| Destination Site Address | destinationDataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Destination Folder | destinationFolderPath | True | string | Destination Folder |
| If another folder is already there | nameConflictBehavior | True | integer | Pick one of the options available |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Create an approval request for an item or file

Creates an approval request for an item or file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library | table | True | string | SharePoint list or library name. |
| Id | id | True | integer | Id of the item the approval request is being created for. |
| Approval Type | approvalType | True | integer | Select an approval type. |
| Approval Schema | approvalSchema | True | dynamic | Schema for the selected approval type. |

Retorna: Output object of the new approval request Body ApprovalData

## Create file

Uploads a file to a SharePoint site. Make sure to pick an existing library.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Folder Path | folderPath | True | string | Must start with an existing library. Add folders if needed. |
| File Name | name | True | string | Name of the file. |
| File Content | body | True | binary | Content of the file. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Create item

Creates a new item in a SharePoint list.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| List Name | table | True | string | SharePoint list name |
| Item | item | True | dynamic | Item to create |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.

## Create new document set

Creates a new document set list item.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library | table | True | string | SharePoint library name. |
| Document Set Path | path | True | string | Example: folder1/folder2/dsName |
| Content Type Id | contentTypeId | True | string | Example: 0x0120D520 |
| DynamicProperties | DynamicProperties |  | object |  |

Retorna: The outputs of this operation are dynamic.

## Create new folder

Creates a new folder or folder path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library | table | True | string | SharePoint list or library name. |
| Folder Path | path | True | string | Example: folder1/folder2/folder3 |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view. |

Retorna: The outputs of this operation are dynamic.

## Create sharing link for a file or folder

Create sharing link for a file or folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | SharePoint library name. |
| Item Id | id | True | integer | Id of the file or folder item. |
| Link Type | type | True | string | The type of sharing link to create |
| Link Scope | scope | True | string | Choose who your sharing link gives access to. "Anyone" option will only work if your administrator has enabled it. |
| Link Expiration | expirationDateTime |  | date-time | The date after which the link will expire in yyyy-MM-dd format. Only applicable for anonymous links. |

Retorna: Internal structure for sharing links Body SharingLinkPermission

## Delete attachment

Deletes the specified attachment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List Name | table | True | string | SharePoint list name. |
| Id | itemId | True | integer | Id of the list item the file is attached to. |
| File Identifier | attachmentId | True | string | File identifier for the attachment. |

## Delete file

Deletes the file specified by the file identifier.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Select a file. |

## Delete item

Deletes an item from a SharePoint list.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| List Name | table | True | string | SharePoint list name |
| Id | id | True | integer | Unique identifier of item to be deleted |

## Discard check out

If you check out a file and don’t make changes to it, or you make changes that you don’t want to keep, you can simply discard the checkout, rather than saving the file. If your organization tracks versions, a new version is created each time you check a file back into the library. By discarding the checkout, you can avoid making new versions when you haven’t made any changes to the file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | SharePoint library name. |
| Id | id | True | integer | Id of the list item the file is attached to. |

## Extract folder

Extracts an archive file into a SharePoint folder (example: .zip).

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Source File Path | source | True | string | Path to the source file. |
| Destination Folder Path | destination | True | string | Path to the destination folder. |
| Overwrite Flag | overwrite |  | boolean | Whether or not to overwrite the destination file if it exists. |

Retorna: response array of BlobMetadata

## Generate a document from a form (preview)

Use this action to create documents from a document generation template. Map the template fields to the corresponding content in the data source. Document generation forms is a part of AI in SharePoint Public Preview. For more info on getting started, see: https://learn.microsoft.com/sharepoint/dev/declarative-customization/structured-documents.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Document Library Name | table | True | string | SharePoint document library name. |
| Form Name | form | True | string | Form identifier. |
| Fields | item | True | dynamic | Form field values. |
| View (no effect) | view |  | string | This parameter does nothing. Please do not use. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Generate document using Microsoft Syntex (preview)

Use this action to create documents based on modern templates from Microsoft Syntex. This preview requires a Syntex license. Pricing is subject to change. For more info see: https://docs.microsoft.com/en-us/microsoft-365/contentunderstanding/content-assembly.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Document Library Name | table | True | string | SharePoint document library name. |
| Document Template | template | True | string | Document template. |
| Placeholders | item | True | dynamic | Document placeholder values. |
| Folder Path | folderPath |  | string | Must start with an existing library. |
| File Name | fileName |  | string | Document file name. |
| View (no effect) | view |  | string | This parameter does nothing. Please do not use. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Get all lists and libraries

Get all lists and libraries.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |

Retorna: Represents a list of tables. Body TablesList

## Get attachment content

Returns file contents using the file identifier. The contents can be copied somewhere else, or be used as an attachment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List Name | table | True | string | SharePoint list name. |
| Id | itemId | True | integer | Id of the list item the file is attached to. |
| File Identifier | attachmentId | True | string | File identifier for the attachment. |

Retorna: The content of the attachment. Attachment Content binary

## Get attachments

Returns the list of attachments for the specified list item. You can add a "Get attachment content" step and use the "File identifier" property returned by this action to get to the contents of the file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List Name | table | True | string | SharePoint list name. |
| Id | itemId | True | string | Id of the list item to get attachments from. |

Retorna: response array of SPListItemAttachment

## Get changes for an item or a file (properties only)

Returns information about columns that have changed within a given time window. Note: The list must have Versioning turned on.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library Name | table | True | string | SharePoint list or library name. |
| Id | id | True | integer | Id of the item you want to fetch changes for. |
| Since | since | True | string | Trigger Window Start token or an item version label (ex: 3.0) or an ISO 8601 date (YYYY-MM-DDThh:mmZ). |
| Until | until |  | string | Trigger Window End token or an item version label (ex: 3.0) or an ISO 8601 date (YYYY-MM-DDThh:mmZ). If blank, defaults to latest version. |
| Include Minor Versions | includeDrafts |  | boolean | Boolean for whether to consider changes from minor (draft) versions. |
| Limit Columns by View | view |  | string | Returns only columns defined in a view. |

Retorna: The outputs of this operation are dynamic.

## Get file content

Gets file contents using the file identifier. The contents can be copied somewhere else, or be used as an attachment.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Select a file. |
| Infer content type | inferContentType |  | boolean | Infer content-type based on extension. |

Retorna: The content of the file. File Content binary

## Get file content using path

Gets file contents using the file path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Path | path | True | string | Select a file. |
| Infer content type | inferContentType |  | boolean | Infer content-type based on extension. |

Retorna: The content of the file. File Content binary

## Get file metadata

Gets information about the file such as size, etag, created date, etc. Uses a file identifier to pick the file. Use "Get file properties" action to get to the values stored in the columns in the library.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Select a file. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Get file metadata using path

Gets information about the file such as size, etag, created date, etc. Uses a file path to pick the file. Use "Get file properties" action to get to the values stored in the columns in the library.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Path | path | True | string | Select a file. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Get file properties

Gets the properties saved in the columns in the library for the item specified by the item id. You can add a "Get file content" step and use the "File identifier" property returned by this action to get to the contents of the file. When using this with the On-Premises Data Gateway, the name of the library to connect to may need to be entered manually.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Library Name | table | True | string | SharePoint library name |
| Id | id | True | integer | Unique identifier of item to be retrieved |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.

## Get file thumbnail

Gets the thumbnail of a file by its file identifier.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Select a file. |
| Thumbnail Size | size | True | string | The size of the thumbnail to retrieve. |

Retorna: The thumbnail image content. Thumbnail Content binary

## Get files (properties only)

Gets the properties saved in the columns in the library for all folders and files stored in the library. You can also filter down to the items that match a condition. An "Apply to each" section is usually used to work with the output from this action. When using this with the On-Premises Data Gateway, the name of the library to connect to may need to be entered manually.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Library Name | table | True | string | SharePoint library name |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Limit Entries to Folder | folderPath |  | string | Select a folder, or leave blank for the whole library |
| Include Nested Items | viewScopeOption |  | string | Return entries contained in sub-folders (default = true) |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.

## Get folder metadata

Gets information about the folder. Uses a file identifier to pick the folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Select a folder. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Get folder metadata using path

Gets information about the folder. Uses a folder path to pick the folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Folder Path | path | True | string | Select a folder. |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Get form metadata (preview)

Use this action to get the form metadata, which includes the form ID, title, link, form type, and the output format. It also gets the form questions used to collect information. Document generation forms is a part of AI in SharePoint Public Preview. For more info on getting started, see: https://learn.microsoft.com/sharepoint/dev/declarative-customization/structured-documents.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library Name | table | True | string | SharePoint list name. |
| Form Name | form | True | string | Form identifier. |

Retorna: Represents a table form with its metadata Body TableForm

## Get item

Gets a single item by its id from a SharePoint list.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| List Name | table | True | string | SharePoint list name |
| Id | id | True | integer | Unique identifier of item to be retrieved |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.

## Get items

Gets items from a SharePoint list.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| List Name | table | True | string | SharePoint list name |
| Filter Query | $filter |  | string | An ODATA filter query to restrict the entries returned (e.g. stringColumn eq 'string' OR numberColumn lt 123). |
| Order By | $orderby |  | string | An ODATA orderBy query for specifying the order of entries. |
| Top Count | $top |  | integer | Total number of entries to retrieve (default = all). |
| Limit Entries to Folder | folderPath |  | string | Select a folder, or leave blank for the whole list |
| Include Nested Items | viewScopeOption |  | string | Return entries contained in sub-folders (default = true) |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.

## Get list views

Gets views from a SharePoint list.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List Name | table | True | string | SharePoint list name. |

Retorna: List of Tables array of Table

## Get lists

Gets SharePoint lists from a site.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |

Retorna: Represents a list of tables. Body TablesList

## Grant access to an item or a folder

Grant access to an item or a folder in SharePoint to specific people.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library Name | table | True | string | SharePoint list or library name. |
| Id | id | True | integer | Unique identifier of the item or folder you want to grant access to. |
| Recipients | recipients | True | email | A collection of recipients who will receive the sharing invitation |
| Roles | roleValue | True | string | Specify a role that is to be granted to the recipients |
| Message | emailBody |  | string | A plain text formatted message that is included in the sharing invitation |
| Notify Recipients | sendEmail |  | boolean | Specify whether recipients should receive an email notification message |

## Join hub site

Join the requested site to the hub site. An Approval Token is required to complete the join successfully if that hub requires approval. If applicable, you should specify the same Approval Correlation Id as used in the "Set hub site join status to pending" action.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Requesting Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Hub Site Id | hubSiteId | True | string | Id of the hub site. |
| Approval Token | approvalToken |  | string | Approval token for this request. |
| Approval Correlation Id | approvalCorrelationId |  | string | Approval correlation identifier for this request. |

## List folder

Returns files contained in a SharePoint folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Unique identifier of the folder. |

Retorna: response array of BlobMetadata

## List root folder

Returns files in the root SharePoint folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |

Retorna: response array of BlobMetadata

## Move file

Moves a file. Works in a similar way to the "Move to" command in SharePoint libraries. Returns information about the new file after move.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Current Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File to Move | sourceFileId | True | string | File Identifier |
| Destination Site Address | destinationDataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Destination Folder | destinationFolderPath | True | string | Destination Folder |
| If another file is already there | nameConflictBehavior | True | integer | Pick one of the options available |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Move folder

Moves a folder. Works in a similar way to the "Move to" command in SharePoint libraries. Returns information about the new folder after move.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Current Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Folder to Move | sourceFolderId | True | string | File Identifier |
| Destination Site Address | destinationDataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Destination Folder | destinationFolderPath | True | string | Destination Folder |
| If another folder is already there | nameConflictBehavior | True | integer | Pick one of the options available |

Retorna: The SharePoint version of the BlobMetadataResponse extends the object by adding some additional fields that we want serialized Body SPBlobMetadataResponse

## Resolve person

Returns a single matching user value so it can be assigned to a column of type person. If there are no matches, or multiple matches, this action will error out.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library | table | True | string | Pick the list or library that the column is in. |
| Column | entityId | True | string | Pick the column you want to assign the value to. |
| Email or name | searchValue | True | string | Use the email address, or the full name of the user. |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view. |

Retorna: SharePoint expanded user field Body SPListExpandedUser

## Send an HTTP request to SharePoint

Construct a SharePoint REST API to invoke. Note – This action may execute any SharePoint REST API you have access to. Please proceed with caution.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Method | method | True | string | Http Method |
| Uri | uri | True | string | Example: _api/web/lists/getbytitle('Documents') |
| Headers | headers |  | object | Enter JSON object of request headers |
| Body | body |  | string | Enter request content in JSON |

## Set content approval status

Sets the content approval status for an item in a list or library that has content approval turned on. You must provide an ETag for pages and files. You can get the ETag using the Get File Metadata action. This action is only available for SharePoint Online and SharePoint 2019.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | SharePoint library name. |
| Id | id | True | integer | Id of the item you are setting the status of. |
| Action | approvalAction | True | string | Pick the approval action. |
| Comments | comments |  | string | Add the comments from the approver. |
| ETag | entityTag |  | string | Add an ETag (required for files and pages). |

Retorna: SetApprovalStatus output Body SetApprovalStatusOutput

## Set hub site join status to pending

Set the requested site's hub join request status to pending. The Approval Correlation Id is an optional parameter that helps SharePoint identify a particular hub join request. The requesting site can only have one pending request at a given time.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Requesting Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Approval Correlation Id | approvalCorrelationId |  | string | Approval correlation identifier for this request. |

## Stop sharing an item or a file

Delete all links giving access to an item or a file and remove all people with direct access except for owners.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| List or Library Name | table | True | string | SharePoint list or library name. |
| Id | id | True | integer | Unique identifier of the item or file you want to stop sharing. |

## Update file

Updates the contents of the file specified by the file identifier.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| File Identifier | id | True | string | Select a file. |
| File Content | body | True | binary | Content of the file. |

Retorna: Represents blob datasets metadata response Body BlobMetadataResponse

## Update file properties

Updates the properties stored in columns in a library for the item specified by the item id. Use "Update file" action to update file contents. When using this with the On-Premises Data Gateway, the name of the library to connect to may need to be entered manually.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| Library Name | table | True | string | SharePoint library name |
| Id | id | True | integer | Unique identifier of item to be updated |
| Item | item | True | dynamic | Item with changed properties |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.

## Update file properties using AI Builder model results

Updates the values stored in library columns for a file analyzed by the model specified by the ModelId.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename. |
| Library Name | table | True | string | Library Name. |
| Id | id | True | integer | Unique identifier of item to be updated. |
| ModelId | modelId |  | string | Enter modelId of the Model which is used for prediction |
| PredictResult | predictResult |  | string | Enter request content in JSON |

Retorna: The outputs of this operation are dynamic.

## Update item

Updates an item in a SharePoint list.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Site Address | dataset | True | string | Example: https://contoso.sharepoint.com/sites/sitename |
| List Name | table | True | string | SharePoint list name |
| Id | id | True | integer | Unique identifier of item to be updated |
| Item | item | True | dynamic | Item with changed properties |
| Limit Columns by View | view |  | string | Avoid column threshold issues by only using columns defined in a view |

Retorna: The outputs of this operation are dynamic.
