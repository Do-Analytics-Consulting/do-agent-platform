# Folder actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/folder

> [!IMPORTANT] > To prevent unauthorized access, Windows require administrator rights to access protected folders. To access these resources using the folder actions, run Power Automate with administrator rights. For more information about running Power Automate as an administrator, go to Run Power Automate with elevated rights. Power Automate folder actions enable you to manipulate and organize folders. The **Get special folder** action retrieves the paths for commonly used directories that vary among users and machines. The following example retrieves the desktop directory and stores it in a

Ações: 10

## If folder exists

Mark the beginning of a conditional block of actions depending on whether a folder exists or not.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| If folder | N/A | Exists, Doesn't exist | Exists | Choose the state of the folder to check |
| Folder path | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to check its state |

## Get files in folder

Retrieve the list of files in a folder. To retrieve all files in a specific folder, use the action **Get files in folder**. Specify the folder path in the **Folder** property and then use the * character in the **File filter** property (included by default). In case you want to also include all files included in the subfolder inside the specified folder, enable the **Include subfolders** toggle. The retrieved filepaths are then stored in the output of the action.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to retrieve the list of files from |
| File filter | No | Text value | * | Choose a filter to limit the files retrieved. This parameter allows wild cards, for example, *.txt or document?.doc. To allow for multiple file filters, separate the choices with a semi-colon, for ex… |
| Include subfolders | N/A | Boolean value | False | Specify whether to look into subfolders as well |
| Fail upon denied access to any subfolder | N/A | Boolean value | True | Specify whether to throw an error when trying to get files of a folder with no access rights or ignore those folders |
| Sort by | N/A | No sort, Full name, Root path, Directory, Name, Name without extension, Extensi… | No sort | Specify whether to sort the results and by which criterion |
| Descending | N/A | Boolean value | False | Specify whether to sort the items in descending or ascending order |
| Then by | N/A | No sort, Full name, Root path, Directory, Name, Name without extension, Extensi… | No sort | Specify whether to sort the results by a second criterion |
| Descending | N/A | Boolean value | False | Specify whether to sort the items in descending or ascending order |
| Then by | N/A | No sort, Full name, Root path, Directory, Name, Name without extension, Extensi… | No sort | Specify whether to sort the results by a third criterion |
| Descending | N/A | Boolean value | False | Specify whether to sort the items in descending or ascending order |

Produz: `Files` (List of Files)

Exceções: Folder doesn't exist; Can't retrieve list of files

## Get subfolders in folder

Retrieve the list of subfolders in a folder.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to retrieve the list of subfolders from |
| Folder filter | No | Text value | * | Choose a filter to limit the subfolders retrieved. This parameter allows wild cards, for example, Doc* or Document?. To allow for multiple folder filters, separate the choices with a semi-colon, for … |
| Include subfolders | N/A | Boolean value | False | Specify whether to look into the subfolders and retrieve their subfolders (and so on) as well |
| Fail upon denied access to any subfolder | N/A | Boolean value | True | Specify whether to throw an error when trying to get subfolders of a folder with no access rights or ignore those folders |
| Sort by | N/A | No sort, Full name, Root path, Directory, Name, Name without extension, Extensi… | No sort | Specify whether to sort the results and by which criterion |
| Descending | N/A | Boolean value | False | Specify whether to sort the items in descending or ascending order |
| Then by | N/A | No sort, Full name, Root path, Directory, Name, Name without extension, Extensi… | No sort | Specify whether to sort the results by a second criterion |
| Descending | N/A | Boolean value | False | Specify whether to sort the items in descending or ascending order |
| Then by | N/A | No sort, Full name, Root path, Directory, Name, Name without extension, Extensi… | No sort | Specify whether to sort the results by a third criterion |
| Descending | N/A | Boolean value | False | Specify whether to sort the items in descending or ascending order |

Produz: `Folders` (List of Folders)

Exceções: Folder doesn't exist; Can't retrieve list of subfolders

## Create folder

Create a new folder.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Create new folder into | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to create a new folder in |
| New folder name | No | Text value |  | Enter the text, or a text variable, to be the name of the new folder |

Produz: `NewFolder` (Folder)

Exceções: Folder doesn't exist; Can't create folder; New folder path and name are empty

## Delete folder

Delete an existing folder and its contents (files and subfolders).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder to delete | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to delete. Remember that all contents of that folder and its subfolders are deleted too. |

Exceções: Folder doesn't exist; Can't delete folder

## Empty folder

Delete all the contents of a folder (files and subfolders) without deleting the folder itself.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder to empty | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to delete its contents |

Exceções: Folder doesn't exist; Can't delete folder's contents

## Copy folder

Copy a folder into a destination folder.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder to copy | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to copy. If the folder path ends with a \ only the contents of the folder (files + subfolders) are copied. Otherwise,… |
| Destination folder | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to be the destination folder |
| If folder exists | N/A | Do nothing, Overwrite | Do nothing | Specify whether to overwrite files or not copy them at all, if the destination folder already exists. If the folder exists, but the files have different names, the old files still remain in the folde… |

Produz: `CopiedFolder` (Folder)

Exceções: Folder doesn't exist; Destination folder doesn't exist; Can't copy folder

## Move folder

Move an existing folder into a destination folder.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder to move | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to move |
| Destination folder | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to be the destination folder |

Produz: `MovedFolder` (Folder)

Exceções: Folder doesn't exist; Destination folder doesn't exist; Can't move folder

## Rename folder

Change the name of a folder.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Folder to rename | No | Folder |  | Enter or choose the full path of the folder, or a variable containing the folder, to change its name |
| New folder name | No | Text value |  | Enter the text, or a text variable, to be the new folder name |

Produz: `RenamedFolder` (Folder)

Exceções: Folder doesn't exist; Can't rename folder

## Get special folder

Retrieve the path of a Windows' special folder (such as Desktop, My Pictures, Internet Cache etc.).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Special folder name | N/A | Programs, Personal, Favorites, Startup, Recent, Send To, Start Menu, Music, Des… | Desktop | Choose the name of the special folder (like My Documents or Desktop). This option is independent of path, to find the special folder on any computer regardless of path specifics. |

Produz: `SpecialFolderPath` (Folder)
