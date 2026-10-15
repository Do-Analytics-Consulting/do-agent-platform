# FTP

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/ftp

Use the FTP action group to upload and download files and manipulate directories on FTP servers. To establish an FTP connection, use the **Open FTP connection** action. The following example has a specified host, port, and credentials. Additionally, the set timeout makes the action fail if the connection isn't established on time. :::image type="content" source="media/ftp/open-ftp-connection-example.png" alt-text="Screenshot of the Open FTP connection action."::: Download files using the **Download file(s) from FTP** action. The following example shows the connection variable in use and the se

Ações: 15

## Open FTP connection

This action establishes a specific connection to a remote FTP server, and stores that connection as a variable for later use.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Host | No | Text value |  | Enter the FTP server address here. |
| Port | Yes | Numeric value | 21 | Enter the FTP server port here. |
| Active mode | N/A | Boolean value | False | Specify the mode of the connection |
| Username | No | Text value |  | Specify the username of the FTP account to use |
| Password | Yes | Direct encrypted input or Text value |  | Specify the password of the FTP account to use |
| Timeout | Yes | Numeric value | 10 | Set the time in seconds that you want to wait for the connection to be established before the action fails |

Produz: `FTPConnection` (FTP connection)

Exceções: Login failure error; Connection error

## List FTP directory

This action returns the subdirectories and files contained in the current directory of an FTP connection.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Connection | No | FTP connection |  | The FTP connection |
| Path | Yes | Text value |  | The path that you want to list. |

Produz: `Directories` (List of FTP directories), `Files` (List of FTP files)

Exceções: Listing error; Not connected error; Directory doesn't exist error

## Open secure FTP connection

This action establishes a specific secure connection to a remote FTP server, and stores that connection as a variable for later use.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Host | No | Text value |  | Enter the FTP server address here. |
| Port | Yes | Numeric value | 22 | Enter the FTP server port here. |
| Active mode | N/A | Boolean value | True | Specify the mode of the connection |
| Secure FTP Protocol | N/A | SFTP, FTPS explicit, FTPS implicit | SFTP | Choose the FTP protocol you wish to use to encrypt your connection |
| Authentication method | N/A | Username and password, Private key, Private key and passphrase | Username and password | Choose the method you wish to use to authenticate yourself on the FTP server |
| User name | No | Text value |  | Specify the username of the FTP account to use |
| Password | Yes | Direct encrypted input or Text value |  | Specify the password of the FTP account you wish to use |
| Path to private key | No | Text value |  | Enter the file path to the private-key to be used for authentication |
| Private key pass phrase | Yes | Direct encrypted input or Text value |  | Enter a variable containing the private-key pass phrase here |
| Timeout | Yes | Numeric value | 10 | Set the time in seconds that you want to wait for the connection to be established before the action fails |

Produz: `SftpConnection` (FTP connection)

Exceções: Login failure error; Connection error

## Close connection

This action closes an open FTP connection.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Connection | No | FTP connection |  | The FTP connection |

Exceções: Not connected error

## Change working directory

This action sets the current working directory for an FTP connection.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Connection | No | FTP connection |  | The FTP connection |
| Set working directory to | No | Text value |  | Set the path to be set as the working directory |

Exceções: Not connected error; Directory doesn't exist error; Can't change working directory error

## Download file(s) from FTP

Downloads one or more files from an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| Download into folder | No | Folder |  | The folder to be the destination of the file(s) that will be downloaded |
| File(s) to download | No | List of FTP files |  | The file(s) to download |
| Transfer type | N/A | Auto, Binary, ASCII | Auto | Enter ASCII or binary to specify the method for downloading a single file. If the file type is uncertain, or more than one is downloaded, choose Auto to follow the transfer rules specified in options |
| If file exists | N/A | Overwrite, Do not download, Download with unique name | Overwrite | Specify what to do if the file already exists. Overwrite writes over the original file so you can't access it anymore, and download with unique name adds an underscore and a sequential number to the … |

Exceções: Not connected error; Remote file doesn't exist error; Directory doesn't exist error; FTP connection aborted error; Can't download file error

## Download folder(s) from FTP

Downloads one or more folders from an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| Folder(s) to download | No | List of FTP directories |  | The name of the folder path(s), or FTP folder(s) to download |
| Download into local folder | No | Folder |  | The full path of the destination of the FTP folder(s) you're downloading |

Exceções: Not connected error; Remote directory doesn't exist error; Directory doesn't exist error; FTP connection aborted error; Can't download directory error

## Upload File(s) to FTP

Uploads one or more files to an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| File(s) to upload | No | List of Files |  | The file(s) to upload |
| Remote location | Yes | Text value |  | The location where the files should be uploaded |
| Transfer type | N/A | Auto, Binary, ASCII | Auto | Enter ASCII or binary to specify the method for downloading a single file. If you're not sure what type the file will be, or if you're downloading more than one, choose Auto to follow the transfer ru… |
| If file exists | N/A | Overwrite, Do not download, Download with unique name | Overwrite | Specify what to do if the file already exists. Overwrite writes over the original file so you can't access it anymore, and Download with Unique Name adds an underscore and a sequential number to the … |

Exceções: Not connected error; File not found error; FTP connection aborted error; Upload file error

## Upload folder(s) to FTP

Uploads one or more folders to an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| Folder(s) to upload | No | List of Folders |  | The folder(s) to upload. The folders being uploaded shouldn't already exist within the active directory of the FTP server |
| Remote location | No | Text value |  | The location where the folders should be uploaded |

Exceções: Not connected error; Remote directory doesn't exist error; FTP connection aborted error; Upload directory error

## Delete FTP file

Deletes one or more files from an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| Files to delete | No | List of FTP files |  | The files to delete |

Exceções: Not connected error; File not found error; Can't delete file error

## Rename FTP File

Renames a file that resides on an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| File to rename | No | FTP file |  | The file to rename |
| New file name | No | Text value |  | The new name for the file. If you enter a name with a path, the file will also be moved to that location. If the location doesn't exist, it will throw an exception |

Exceções: Not connected error; Can't rename file error; File not found error

## Create FTP directory

Creates a directory on an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| New directory | No | FTP directory |  | The new directory. If a path is specified, all of the new folders leading to the new directory will be created |

Exceções: Access denied error; File exists error; Create directory error; Directory doesn't exist error; Not connected error

## Delete FTP directory

Deletes a directory from an FTP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| Directory to delete | No | FTP directory |  | The folder to be deleted. Everything in the folder will be deleted as well |

Exceções: Delete directory error; Remote directory doesn't exist error; Working directory change error; Not connected error

## Invoke FTP command

Invokes the given literal FTP command on the server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an open FTP connection action |
| FTP command | No | Text value |  | The command to run along with any arguments. For example, you could run FEAT, or CHMOD here |
| Valid reply code(s) | Yes | Text value |  | The code(s) that could be returned by the command, separated by semi-colon. If the FTP command returns a code that wasn't entered here, this action will throw an exception. Only applies over simple F… |

Produz: `ReplyCode` (Text value), `ReplyText` (Text value)

Exceções: Invoke command error; Not connected error

## Synchronize directories

Synchronize the files and subdirectories of a given Folder with a given remote FTP directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| FTP connection | No | FTP connection |  | The FTP connection to work with. This variable must have been previously specified in an Open FTP connection action |
| Synchronization direction | N/A | Remote -> local (Download), Local -> remote (Upload) | Remote -> local (Download) | Direction of the Synchronization method. Whether the local folder will be synchronized to the remote directory (DOWNLOAD) or the remote directory will be synchronized to the local folder (UPLOAD) |
| Files to sync | N/A | All files, Only files matching the file filter, Only files not matching the fil… | All files | Choose whether you want to synchronize all files, or you want to use a file filter to include or exclude a specific set of files |
| File filter | No | Text value | * | File-name pattern that controls which files will be included or excluded. This option allows wildcards such as "*.txt", "document?.doc". The option also allows for multiple filters by using coma as a… |
| Local folder | No | Folder |  | Name of the local folder to be synchronized |
| FTP directory | Yes | FTP directory | / | Name of the FTP directory to be synchronized |
| Delete if source is absent | N/A | Boolean value | False | This option will delete a file or folder that exists in the target directory and not the source. |
| Include subdirectories | N/A | Boolean value | True | This option will include subdirectories in the synchronization process. |
| Time difference in hours | Yes | Numeric value | 0 | Time difference in hours of the remote server in case it operates on a different Time Zone. |
| Time difference in minutes | Yes | Numeric value | 0 | Time difference in Minutes of the remote server in case it operates on a different Time Zone. |
| Time difference ahead | N/A | Boolean value | True | Specify whether the server's time zone is ahead or not. |

Produz: `FtpFilesAdded` (List of FTP files), `FtpFilesModified` (List of FTP files), `FtpFilesDeleted` (List of FTP files), `FilesAdded` (List of Files), `FilesModified` (List of Files), `FilesDeleted` (List of Files)

Exceções: Listing error; Not connected error; File not found error; FTP connection aborted error; Upload file error; Remote file doesn't exist error; Can't download file error; Delete directory error; Synchronization failed error
