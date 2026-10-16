# OneNote (Business)

Fonte: https://learn.microsoft.com/en-us/connectors/onenote/

Ações: 9. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Create a page in Quick Notes

Create a new page in the Quick Notes section.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Page Content | pageContent | True | html | Page content. |

Retorna: Body Page

## Create page in a section

Create new page in a specified section.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |
| Notebook section | sectionId | True | string | API URL of the section pages. |
| Page Content | pageContent | True | html | Page content. |

Retorna: Body Page

## Create section in a notebook

Create section in a notebook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |
| Name of the new section | name | True | string | The name of the new section. |

Retorna: Body CreateSectionInNotebookResponse

## Delete a page

Delete a page.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |
| Notebook section | sectionId | True | string | API URL of the section pages. |
| Page Id | pageId | True | string | Unique id of the page. |

## Get page content

Get HTML page content.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |
| Notebook section | sectionId | True | string | API URL of the section pages. |
| Page Id | pageId | True | string | Unique id of the page. |

Retorna: The page HTML content response string

## Get pages for a specific section

Get pages for a specific section.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |
| Notebook section | sectionId | True | string | API URL of the section pages. |

Retorna: Body GetPagesInSectionResponse

## Get recent notebooks

Get recent notebooks.

Retorna: response array of Notebook

## Get sections in notebook

Get sections in a specific notebook.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |

Retorna: `value` (array of SectionListItem)

## Update page content

Update HTML page content.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Notebook Key | notebookKey | True | string | A key identifying the notebook. Note this is specific to the API and cannot be hand-typed. |
| Notebook section | sectionId | True | string | API URL of the section pages. |
| Page Id | pageId | True | string | Unique id of the page. |
| Target | target |  | string | The element to update. |
| Action | action |  | string | The action to perform on the target element. |
| Location | position |  | string | The location to add the supplied content. |
| Content | content |  | html | The new content. |

Retorna: The page HTML content response string
