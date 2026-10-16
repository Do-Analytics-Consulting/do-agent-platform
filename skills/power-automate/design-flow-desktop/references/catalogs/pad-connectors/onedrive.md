# OneDrive

Fonte: https://learn.microsoft.com/en-us/connectors/onedrive/

Ações: 28. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Add file tag

This operation adds a tag to a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Tag | tag | True | string | The name of the tag. |

Retorna: Tags Body Tags

## Convert file (Preview)

This operation converts a file to another format. The list of supported conversions can be found at https://aka.ms/onedriveconversions

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Target type | type |  | string | The target file type |

Retorna: The content of the file. File content binary

## Convert file using path (Preview)

This operation converts a file to another format using the path. The list of supported conversions can be found at https://aka.ms/onedriveconversions

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | path | True | string | The unique path of the file. |
| Target type | type |  | string | The target file type |

Retorna: The content of the file. File content binary

## Copy file

This operation copies a file within OneDrive.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Destination File Path | destination | True | string | The destination file path, including target filename. |
| Overwrite | overwrite |  | boolean | Overwrites the destination file if set to 'true'. |

Retorna: Blob metadata Body BlobMetadata

## Copy file using path

This operation copies a file within OneDrive by path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | source | True | string | The unique path of the file. |
| Destination File Path | destination | True | string | The destination file path, including target filename. |
| Overwrite | overwrite |  | boolean | Overwrites the destination file if set to 'true'. |

Retorna: Blob metadata Body BlobMetadata

## Create file

This operation creates a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder Path | folderPath | True | string | The unique path of the folder. |
| File Name | name | True | string | The name of the file. Certain characters are disallowed by OneDrive and will be replaced by underscores. |
| File Content | body | True | binary | The content of the file. |

Retorna: Blob metadata Body BlobMetadata

## Create share link

This operation creates a share link for a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Link type | type | True | string | The type of link |

Retorna: Body SharingLink

## Create share link [DEPRECATED]

This action has been deprecated. Please use Create share link instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Link type | type | True | string | The type of link |

Retorna: Body SharingLink

## Create share link by path

This operation creates a share link for a file using the path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | path | True | string | The unique path of the file. |
| Link type | type | True | string | The type of link |

Retorna: Body SharingLink

## Create share link by path [DEPRECATED]

This action has been deprecated. Please use Create share link by path instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | path | True | string | The unique path of the file. |
| Link type | type | True | string | The type of link |

Retorna: Body SharingLink

## Delete file

This operation deletes a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |

## Extract archive to folder

This operation extracts an archive file into a folder (example: .zip). Maximum archive size is 50 MB and 100 files inside.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Source Archive File Path | source | True | string | The path to the archive file. |
| Destination Folder Path | destination | True | string | The path to extract the archive contents. |
| Overwrite | overwrite |  | boolean | Overwrites the destination files if set to 'true'. |

Retorna: response array of BlobMetadata

## Find files in folder

This operation finds files within a folder using search or name pattern match.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Search Query | query | True | string | The search query to use |
| Folder | id | True | string | The unique identifier of the folder. |
| File Search Mode | findMode | True | string | The search method to use. "Search" mode searches your OneDrive using the search query (similar a normal search engine). When "Regular Expression Pattern Match" mode is selected, the search query will… |
| Number of files to return | maxFileCount |  | integer | Maximum number of files to return (1-100) |

Retorna: response array of BlobMetadata

## Find files in folder by path

This operation finds files within a folder by path using search or name pattern match.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Search Query | query | True | string | The search query to use |
| Folder Path | path | True | string | The unique path of the folder. |
| File Search Mode | findMode | True | string | The search method to use. "Search" mode searches your OneDrive using the search query (similar a normal search engine). When "Regular Expression Pattern Match" mode is selected, the search query will… |
| Number of files to return | maxFileCount |  | integer | Maximum number of files to return (1-100) |

Retorna: response array of BlobMetadata

## Get file content

This operation gets the content of a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Infer Content Type | inferContentType |  | boolean | A boolean value (true, false) to infer content-type based on extension. |

Retorna: The content of the file. File content binary

## Get file content using path

This operation gets the content of a file using the path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | path | True | string | The unique path of the file. |
| Infer Content Type | inferContentType |  | boolean | A boolean value (true, false) to infer content-type based on extension. |

Retorna: The content of the file. File content binary

## Get file metadata

This operation gets the metadata for a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |

Retorna: Blob metadata Body BlobMetadata

## Get file metadata using path

This operation gets the metadata of a file using the path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | path | True | string | The unique path of the file. |

Retorna: Blob metadata Body BlobMetadata

## Get file tags

This operation gets the tags of a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |

Retorna: Tags Body Tags

## Get file thumbnail

This operation gets the thumbnail of a file. The thumbnail will only be valid for 6 hours.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Thumbnail Size | size | True | string | The size of the thumbnail to retrieve. |

Retorna: Thumbnail response data Body Thumbnail

## List files in folder

This operation gets the list of files and subfolders in a folder.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder | id | True | string | The unique identifier of the folder. |

Retorna: Represents a page of blob metadata. Body BlobMetadataPage

## List files in folder [DEPRECATED]

This action has been deprecated. Please use List files in folder instead.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Folder | id | True | string | The unique identifier of the folder. |
| Include subfolders | includeSubfolders |  | boolean | Include items in subfolders |

Retorna: response array of BlobMetadata

## List files in root folder

This operation gets the list of files and subfolders in the root folder.

Retorna: response array of BlobMetadata

## Move or rename a file

This operation moves or renames a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Destination File Path | destination | True | string | The destination file path, including target filename. |
| Overwrite | overwrite |  | boolean | Overwrites the destination file if set to 'true'. |

Retorna: Blob metadata Body BlobMetadata

## Move or rename a file using path

This operation moves or renames a file using the path.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File Path | source | True | string | The unique path of the file. |
| Destination File Path | destination | True | string | The destination file path, including target filename. |
| Overwrite | overwrite |  | boolean | Overwrites the destination file if set to 'true'. |

Retorna: Blob metadata Body BlobMetadata

## Remove file tag

This operation removes a tag from a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| Tag | tag | True | string | The name of the tag. |

## Update file

This operation updates a file.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| File | id | True | string | The unique identifier of the file. |
| File Content | body | True | binary | The content of the file. |

Retorna: Blob metadata Body BlobMetadata

## Upload file from URL

This operation uploads a file from a URL to OneDrive.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Source URL | source | True | string | The url to the source file. |
| Destination File Path | destination | True | string | The destination file path, including target filename. |
| Overwrite | overwrite |  | boolean | Overwrites the destination file if set to 'true'. |

Retorna: Blob metadata Body BlobMetadata
