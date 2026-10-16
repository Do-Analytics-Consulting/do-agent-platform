# Active Directory actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/activedirectory

Active Directory actions require a connection to an Active Directory server. Establish the connection using the **Connect to server** action and an LDAP path. The LDAP path specifies the domain controllers and should have the following format: ```LDAP path LDAP://DC=contoso,DC=demo ``` If you work with groups, objects, or users, you need to specify also their location. The **Location** field specifies the container and the domain controller, and should have the following format: ```LDAP path CN=Users,DC=contoso,DC=demo ``` After getting all the distinguished names using the **dsquery user** co

Ações: 15

## Create group

Creates a group in the Active Directory. > [!IMPORTANT] > Make sure you that Power Automate for desktop is operating with elevated rights when executing a flow containing the **Create a group** action

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Group name | No | Text value |  | The name of the newly created group |
| Location | Yes | Text value |  | The location that the group will be created in |
| Description | Yes | Text value |  | The description for the group |
| Group scope | N/A | Local, Global, Universal | Global | The scope of the group in the Active Directory |
| Group type | N/A | Security, Distribution | Security | The type of the group |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object already exists; Active Directory error

## Get group info

Gets information about a group from the Active Directory server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |

Produz: `GroupInfo` (Group info)

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Active Directory error

## Get group members

Gets the members of a group in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |

Produz: `GroupMembers` (List of Group members)

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Active Directory error

## Modify group

Modifies a group in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |
| Operation | N/A | Rename group, Delete group, Add user, Remove user | Rename group | Select the operation to perform |
| New name | No | Text value |  | The new name for the group |
| User distinguished name | No | Text value |  | Specify the user's distinguished name |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Object already exists; Active Directory error

## Create object

Creates an object in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Location | Yes | Text value |  | The location that the group will be created in |
| Object type | N/A | Computer, Organizational unit | Computer | The type of the object |
| Object name | No | Text value |  | The name of the newly created object |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object already exists; Invalid attribute syntax; Active Directory error

## Delete object

Deletes an object in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Active Directory error

## Move object

Moves an object in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |
| Move to location | No | Text value |  | The location for the object to be moved to |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Active Directory error; Location can't be empty

## Rename object

Renames an object in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |
| New name | No | Text value |  | Type the new name for the group |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Object already exists; Active Directory error

## Create user

Creates a user in the Active Directory. > [!IMPORTANT] > Make sure you that Power Automate for desktop is operating with elevated rights when executing a flow containing the **Create user** action

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Location | Yes | Text value |  | The location that the group will be created in |
| First name | No | Text value |  | The first name of the user |
| Initials | Yes | Text value |  | The initials of the user |
| Last name | Yes | Text value |  | The last name of the user |
| Username | No | Text value |  | The username of the user |
| Password | No | Direct encrypted input or Text value |  | The password of the user |
| Password never expires | N/A | Boolean value | False | Specify whether the password of the user will expire |
| Disabled account | N/A | Boolean value | False | Specify whether the account will be disabled |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object already exists; Couldn't set or update password; Active Directory error

## Get user info

Gets a user's information in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |

Produz: `UserInfo` (User info)

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Active Directory error

## Modify user

Modify a user in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |
| Operation | N/A | Enable/disable user, Rename user, Delete user, Reset password | Enable/disable user | Select the operation to be performed |
| Enable user | N/A | Boolean value | False | Enable or disable the user |
| New name | No | Text value |  | Type the new name for the group |
| New password | No | Direct encrypted input or Text value |  | Type the new password for the group |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Object already exists; Invalid attribute syntax; Active Directory error; Couldn't set or update password

## Unlock user

Unlocks an Active Directory user.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Active Directory error

## Update user info

Updates a user's information in the Active Directory.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
| Distinguished name | No | Text value |  | The distinguished name of the Active Directory entry |
| Display name | Yes | Text value |  | The display name of the user |
| First name | Yes | Text value |  | The first name of the user |
| Initials | Yes | Text value |  | The initials of the user |
| Last name | Yes | Text value |  | The last name of the user |
| Title | Yes | Text value |  | The title of the user |
| The email of the user | Yes | Text value |  | The email of the user |
| The company of the user | Yes | Text value |  | The company of the user |
| Telephone number | Yes | Text value |  | The telephone number of the user |
| Extension | Yes | Text value |  | The extension of the user |
| City | Yes | Text value |  | The city of the user |
| Postal code | Yes | Text value |  | The postal code of the user |
| State | Yes | Text value |  | The state of the user |
| Country | N/A | Afghanistan, Åland Islands, Albania, Algeria, American Samoa, Andorra, Angola, … | None | The country of the user as a two-letter code (ISO 3166-1 alpha-2) |

Exceções: Authentication error; Invalid operation; The server isn't operational; Unauthorized access; Active Directory entry not found; Object doesn't exist on server; Couldn't set or update password; Active Directory error

## Connect to server

Connects to an Active Directory server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| LDAP path | No | Text value |  | The LDAP path of the Active Directory server |
| Use authentication | N/A | Boolean value | False | Specify whether authentication is needed to connect to the server |
| Username | No | Text value |  | The user's username |
| Password | No | Direct encrypted input or Text value |  | The user's password |
| Authentication type | N/A | None, Secure, Encryption, Secure sockets layer, Read-only server, Anonymous, Fa… | Secure | Specify the type of authentication to be used |

Produz: `ParentDirectoryEntry` (Active Directory entry)

Exceções: Authentication error; Unauthorized access; The server isn't operational; Invalid operation; Active Directory error

## Close connection

Closes the connection with the Active Directory server.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Parent directory entry | No | Active Directory entry |  | The parent entry of the Active Directory server |
