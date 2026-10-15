# Email actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/email

Before deploying any email action, you have to configure the server that will handle the requests. The **Retrieve email messages** and **Process email messages** actions require an IMAP server, while the **Send email** action requires an SMTP server. Common IMAP ports: * 143 (non-encrypted and TLS) * 993 (secure IMAP) Common IMAP servers: * imap-mail.outlook.com (Outlook.com) * outlook.office365.com (Office365.com) * imap.mail.yahoo.com (Yahoo mail) * imap.gmail.com (Google mail) Common SMTP ports: * 25 (non-encrypted) * 587 (non-encrypted and TLS) * 465 (SSL) Common SMTP servers: * smtp-mail.

Ações: 3

## Retrieve email messages

Retrieves email messages from an IMAP server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| IMAP server | No | Text value |  | The IMAP server address (e.g. imap.gmail.com) |
| Port | Yes | Numeric value | 993 | The port to use for the IMAP server. Usually this port is 993 |
| Enable SSL | N/A | Boolean value | True | Specify whether to use a secure connection to communicate with the IMAP Server |
| User name | No | Text value |  | The username of the email account to access |
| Password | No | Direct encrypted input or Text value |  | The password of the email account to access |
| Accept untrusted certificates | N/A | Boolean value | False | Specify whether untrusted certificates will be accepted |
| Mail folder | No | Text value |  | The name of the IMAP mail-folder (also known as 'mailBox') to retrieve messages from |
| Retrieve | N/A | All email messages, Unread email messages only, Read email messages only | All email messages | Specify whether to retrieve all messages in the folder or only the unread ones |
| Mark As read | N/A | Boolean value | True | Specify whether to mark as read the retrieved messages or leave them as is |
| "From" field contains | Yes | Text value |  | The full email address of the sender whose messages will be retrieved. Leave this attribute blank to retrieve all messages regardless of the sender |
| "To" field contains | Yes | Text value |  | The full email address(es) of the recipient(s) (separated by space if more than one) for the messages that will be retrieved. Leave this attribute blank to retrieve all messages regardless of the rec… |
| "Subject" contains | Yes | Text value |  | The key phrase to find within the email subject. Leave this attribute blank to retrieve all emails regardless of their subject |
| 'Body' contains | Yes | Text value |  | The key phrase to find within the email body. Leave this attribute blank to retrieve all emails regardless of their content |
| Save attachments | N/A | Save attachments, Do not save attachments | Do not save attachments | Specify whether to save the attachments of the emails retrieved or not |
| Save attachments into | No | Folder |  | The folder to save the attachments |

Produz: `RetrievedEmails` (List of Mail Messages)

Exceções: Failed to connect to IMAP server; Failed to authenticate to the IMAP server; Specified mail-folder doesn't exist; Failed to save attachments; Failed to retrieve emails

## Process email messages

Moves, deletes or marks as unread an email (or a list of emails) retrieved by a Retrieve emails action.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| IMAP server | No | Text value |  | The IMAP server address (e.g. imap.gmail.com) |
| Port | Yes | Numeric value | 993 | The port to use for the IMAP server. Usually this port is 993 |
| Enable SSL | N/A | Boolean value | True | Specify whether to use a secure connection to communicate with the IMAP server |
| Username | No | Text value |  | The username of the email account to access |
| Password | No | Direct encrypted input or Text value |  | The password of the email account to access |
| Accept Untrusted Certificates | N/A | Boolean value | False | Specify whether untrusted certificates will be accepted |
| Email(s) to process | No | List of Mail Messages |  | The email or list of emails to process. This parameter should contain a variable populated by a Retrieve emails action |
| Operation | N/A | Delete emails from server, Mark emails as unread, Move emails to mail folder, M… | Move emails to mail folder | The operation you want to perform on the specified email messages |
| Mail folder | No | Text value |  | The name of the mail folder to which the emails will be moved |

Exceções: Failed to connect to IMAP server; Specified mail-folder doesn't exist; Failed to process emails

## Send email

Creates and sends a new email message.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| SMTP server | No | Text value |  | The SMTP server address |
| Server port | Yes | Numeric value | 25 | The port to use for the server. Usually this port is 25 |
| Enable SSL | N/A | Boolean value | False | Specify whether or not to communicate with the server through a secure connection |
| SMTP Server needs authentication | N/A | Boolean value | False | Specify whether the server requires authentication |
| User name | No | Text value |  | The username of the email account to access |
| Password | No | Direct encrypted input or Text value |  | The password of the email account to access |
| Accept untrusted certificates | N/A | Boolean value | False | Specify whether untrusted certificates will be accepted |
| From | No | Text value |  | The sender's email address |
| Sender display name | Yes | Text value |  | The sender's display name |
| To | No | Text value |  | The email(s) of the recipient(s). If more than one email is entered, the list of addresses should be separated by semi-colons |
| CC | Yes | Text value |  | The email(s) of the Cc recipient(s). If more than one email is entered, the list of addresses should be separated by semi-colons |
| BCC | Yes | Text value |  | The email(s) of the BCC (hidden) recipient(s). If more than one email is entered, the list of addresses should be separated by semi-colons |
| Subject | Yes | Text value |  | The subject of the email |
| Body | Yes | Text value |  | The body of the email |
| Body Is HTML | N/A | Boolean value | False | Specify whether the body of the email will be interpreted as HTML coding |
| Attachment(s) | Yes | List of Files |  | The full path of any attachment(s), or a file or a list of files. Multiple files should be enclosed in double quotes (") and separated by a space character |

Exceções: Invalid email address; Failed to send email; Attachment not found
