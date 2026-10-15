# Exchange Server actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/exchange

> [!WARNING] > This group of actions is intended for Exchange Server automation scenarios. To automate Exchange Online, use the corresponding Office 365 cloud connectors in cloud flows. The Exchange Server actions enable you to connect to an Exchange server and manage your correspondence. Exchange Server actions require a connection to an Exchange server that you can establish using the **Connect to Exchange server** action. The following example contains a manually populated server address rather than using auto-discovery. The credentials are set to **user defined**, so the domain, username,

Ações: 4

## Connect to Exchange server

Open a new connection to an Exchange server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Exchange server version | N/A | Exchange 2010, Exchange 2010 SP1, Exchange 2010 SP2, Exchange 2013, Exchange 20… | Exchange 2013 SP1 | The version of the Exchange server |
| Connection type | N/A | Auto discovery, Exchange server address | Auto discovery | Specifies how to connect to the Exchange server |
| Server address | No | Text value |  | The Exchange server address |
| Email address | No | Text value |  | The Exchange account email address |
| Credentials | N/A | Exchange default, User defined | Exchange default | Specifies the way to provide the user's Exchange credentials |
| Domain | Yes | Text value |  | The Exchange account domain. To extract the account domain from the username, left this field empty |
| Username | No | Text value |  | The Exchange account username |
| Password | No | Direct encrypted input or Text value |  | The Exchange account password |
| Timeout | Yes | Numeric value | 30 | The time in seconds to wait for the connection to be established before the action fails |

Produz: `ExchangeConnection` (Exchange connection)

Exceções: Failed to connect to the Exchange server

## Retrieve Exchange email messages

Retrieve email messages from the specified Exchange server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Exchange connection | No | Exchange connection |  | The Exchange connection. Create an Exchange connection with the 'Connect to Exchange server' action |
| Mailbox type | N/A | Personal, Shared | Personal | The type of the mailbox to retrieve email messages from |
| Shared mailbox address | No | Text value |  | The address of the shared mailbox to retrieve email messages from |
| Retrieve email messages from custom folder | N/A | Boolean value | False | Specifies whether to retrieve email messages from a custom folder or a predefined Exchange folder |
| Exchange folder | N/A | Inbox, Deleted items, Drafts, Outbox, Sent items, Junk email | Inbox | A predefined Exchange folder to retrieve email messages from |
| Mail folder | No | Text value | Inbox | The name or path (e.g. folder1\folder2) of the mail-folder to retrieve email messages from |
| Retrieve | N/A | All email messages, Unread email messages only, Read email messages only | Unread email messages only | Specifies whether to retrieve all email messages in the folder or only the unread ones |
| Mark as read | N/A | Boolean value | True | Specifies whether to mark as read the retrieved email messages or leave them as is |
| From contains | Yes | Text value |  | The full email address of the sender to retrieve messages from. Leave this attribute blank to retrieve all messages regardless of the sender |
| To contains | Yes | Text value |  | The full email address(es) of the recipient(s) (separated by space if more than one) for the email messages to retrieve. Leave this attribute blank to retrieve all email messages regardless of the re… |
| Subject contains | Yes | Text value |  | The key phrase to find within the email subject. Leave this attribute blank to retrieve all email messages regardless of their subject |
| Body contains | Yes | Text value |  | The key phrase to find within the email body. Leave this attribute blank to retrieve all email messages regardless of their content |
| Attachments | N/A | Save attachments, Do not save attachments | Do not save attachments | Specifies whether to save the attachments of the email messages retrieved or not |
| Save attachments into | No | Folder |  | The folder to save the attachments into |

Produz: `RetrievedEmails` (List of Exchange mail messages)

Exceções: Failed to save attachments; Specified mail-folder doesn't exist; Failed to retrieve email messages

## Send Exchange email message

Create and send a new email message. The **Send Exchange email message** action creates and sends a new email message upon connecting to an Exchange server. Before adding this action, add the **Connect to Exchange server** action to set up a connection to your Exchange server first. The output of this action is the %ExchangeConnection% variable that should be used as input to the **Send Exchange email message** action.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Exchange connection | No | Exchange connection |  | The Exchange connection. Create an Exchange connection with the 'Connect to Exchange server' action |
| From | No | Text value |  | The sender's email address |
| Sender display name | Yes | Text value |  | The sender's display name |
| To | No | Text value |  | The email(s) of the recipient(s). To enter more than one email, separate the list of addresses by semi-colons |
| CC | Yes | Text value |  | The email(s) of the CC recipient(s). To enter more than one email, separate the list of addresses by semi-colons |
| BCC | Yes | Text value |  | The email(s) of the BCC (hidden) recipient(s). To enter more than one email, separate the list of addresses by semi-colons |
| Subject | Yes | Text value |  | The subject of the email |
| Body | Yes | Text value |  | The text of the body |
| Body is HTML | N/A | Boolean value | False | Specifies whether to interpret the body of the email as HTML coding |
| Attachment(s) | Yes | List of Files |  | The full path of any attachment(s). Enclose multiple files in double quotes (") and separate them by a space character |

Exceções: Attachment not found; Failed to send email

## Process Exchange email messages

Move, delete or mark as unread an email message (or a list of email messages).

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Exchange connection | No | Exchange connection |  | The Exchange connection. Create an Exchange connection with the 'Connect to Exchange server' action |
| Email message(s) to process | No | List of Exchange mail messages |  | The email message(s) to process. Use a variable populated by a 'Retrieve Exchange email messages' action |
| Operation | N/A | Delete email messages from server, Mark email messages as unread, Move email me… | Move email messages to mail folder | Specifies which operation to perform on the specified email messages |
| Mailbox type | N/A | Personal, Shared | Personal | The type of the mailbox to retrieve email messages from |
| Shared mailbox address | No | Text value |  | The address of the shared mailbox to retrieve email messages from |
| Move to custom folder | N/A | Boolean value | False | Specifies whether to move email messages to a custom folder or a predefined Exchange folder |
| Exchange folder | N/A | Inbox, Deleted items, Drafts, Outbox, Sent items, Junk email | Inbox | A predefined Exchange folder to move email messages from |
| Mail folder | No | Text value | Inbox | The name or path (e.g. folder1\folder2) of the mail-folder to move email messages to |

Exceções: Specified mail-folder doesn't exist; Failed to process email messages
