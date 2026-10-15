# CyberArk actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/cyberark

CyberArk offers an identity security platform that secures human and machine identities from end-to-end. Power Automate enables you to retrieve credentials from CyberArk through the **Get password from CyberArk** action. > [!NOTE] > To retrieve credentials from CyberArk, Power Automate issues web requests to CyberArk’s Central Credential Provider web service (AIMWebService). To find the required information to populate the action, see the following instructions: - **Application ID**: To find the application ID, open CyberArk Password Vault on a web browser and navigate to the **Applications**

Ações: 1

## Get password from CyberArk

Retrieves a password for a specific application from CyberArk.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Server address | No | Text value |  | The base URI for the web request to connect. For example, `https://yourservice.skytap.com:111` |
| Application ID | No | Text value |  | The application ID to use for the web request. </br></br>To find the application ID, open CyberArk Password Vault on a web browser and navigate to the **Applications** tab. Select **Components**, ope… |
| Safe | No | Text value |  | The safe on CyberArk in which the application belongs |
| Folder | No | Text value |  | The folder necessary for the web request query |
| Object | No | Text value |  | The object necessary for the web request query |
| Extra data | Yes | Text value |  | The extra data (if any) for the web request's query |
| Accept untrusted certificates | N/A | Boolean value | False | Specifies whether to accept untrusted certificates |
| Certificate location | N/A | Don't use certificate, Load certificate from Windows Store, Load certificate fr… | Don't use certificate | Specifies how to load (if needed) the certificate for the request |
| Use only valid certificates | N/A | Boolean value | False | Specifies whether to load only valid certificates from the store |
| Store certificate path | No | Text value |  | The path of the certificate in the certificate store. The certificate is represented by its serial number. The path should use the following format:</br></br> (local path to certificate)/(certificate… |
| Certificates path | No | File |  | The path of the certificate. |
| Certificate password | No | Direct encrypted input or Text value |  | The password for the certificate file |
| Timeout | Yes | Numeric value | 30 | The waiting time (in seconds) to get results from CyberArk |

Produz: `JSONResponse` (Custom object), `CyberArkPassword` (Encrypted value)

Exceções: Failed to send web request; Timeout expired; Error response from web request
