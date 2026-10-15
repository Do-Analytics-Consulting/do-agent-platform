# Compression actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/compression

To compress (or zip) a file, use the **ZIP files** action and specify a path to archive. If the archive already exists, the action will add the selected files. The following example uses a variable to specify the path to archive. **Best compression** ensures maximum file size reduction, and a password adds a layer of security to the archive. :::image type="content" source="media/compression/zip-example.png" alt-text="Screenshot of the ZIP files action."::: The **Unzip files** action works similarly, requiring a path to archive and a destination folder. The following example uses the **Include

Ações: 2

## ZIP files

Compress one or more files or folders into a ZIP archive.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Archive path | No | File |  | The full path of ZIP file to create. If the file already exists, this action adds the new zipped files and/or to the existing ZIP file. If the ZIP file already contains a file or folder with the same… |
| File(s) to zip | No | List of FileSystemObject |  | The full path of the file(s) or folder(s) to include in the ZIP file |
| Compression level | N/A | None, Best speed, Best balance of speed and compression, Best compression | Best balance of speed and compression | The level of compression to use. The higher the compression the smaller the file, though it takes longer to create or access |
| Password | Yes | Direct encrypted input or Text value |  | The password to use for protecting the ZIP. Leave this attribute blank to create a non password-protected ZIP |
| Archive comment | Yes | Text value |  | The comment to include in the ZIP file as a file property |

Produz: `ZipFile` (File)

Exceções: File or folder doesn't exist; File or folder name is invalid; Archive already exists but it isn't a valid ZIP archive; Failed to zip files

## Unzip files

Uncompress one or more files or folders contained in a ZIP archive. > [!NOTE] > Starting with PAD v2.67, unzipping an archive that will result to its contents being placed in a folder that is not a child of the defined Destination folder will throw an "Archive isn't a valid ZIP file" error.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Archive path | No | File |  | The full path of a ZIP file to extract |
| Destination folder | No | Folder |  | The full path of the folder to extract the archive to. This action overwrites files in the folder with the same name as a file in the archive |
| Password | Yes | Direct encrypted input or Text value |  | The password, if any, that is used for this archive. If the ZIP file isn't password-protected, leave this blank |
| Include mask | Yes | Text value |  | The filter to limit the files extracted to the files entered here. This parameter allows wild cards, for example '*.txt' or 'document?.doc' (without the quotes). To allow multiple file filters, separ… |
| Exclude mask | Yes | Text value |  | The filter to limit the files extracted by excluding the file entered here. This parameter allows wild cards, for example, '*.txt' or 'document?.doc' (without the quotes). To allow multiple file filt… |

Exceções: Can't create destination folder; Archive not found; Archive isn't a valid ZIP file; Failed to unzip files
