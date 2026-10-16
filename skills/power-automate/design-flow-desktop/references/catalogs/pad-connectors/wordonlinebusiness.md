# Word Online (Business)

Fonte: https://learn.microsoft.com/en-us/connectors/wordonlinebusiness/

Ações: 3. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Convert Word Document to PDF

Gets a PDF version of the selected file

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select a Word file through File Browse. |
| Extract Sensitivity Label | extractSensitivityLabel |  | boolean | Select if you want to extract Sensitivity label ( false, true). |
| Sensitivity Label Metadata | fetchSensitivityLabelMetadata |  | boolean | A boolean whether to fetch sensitivity label Metadata for associated LabelId. |

Retorna: PDF document binary

## Create a Microsoft Word document with the given content

Creates a Microsoft Word file with the given content in the root directory (use only from Copilot Studio)

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Content | content | True | string | Content of the word document |
| File Name | fileName |  | string | Name of the file |

Retorna: Microsoft Word document URL string

## Populate a Microsoft Word template

Reads a Microsoft Word template to then fill the template fields with selected dynamic values to generate a Word Document.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Location | source | True | string | Select from the drop-down or specify one of the following: - "me" - "SharePoint Site URL" - "users/someone's UPN" - "groups/group Id" - "sites/SharePoint Site URL:/teams/team name:" (colons are requi… |
| Document Library | drive | True | string | Select a document library from the drop-down. |
| File | file | True | string | Select a Word file through File Browse. |
| dynamicFileSchema | dynamicFileSchema |  | dynamic | Dynamic Schema of items in selected File |

Retorna: Microsoft Word document binary
