# HTTP actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/web

HTTP actions enable you to interact with APIs and send web requests that perform various operations, such as uploading and downloading data and files. To send an API request, like POST, GET, PUT, or DELETE, use the **Invoke web service** action. In the action's properties, you must populate the service's URL and the appropriate HTTP method. Additionally, you must choose the request and response content type, such as XML and JSON. The **Custom headers** and **Request body** fields depend on the API, and you have to configure them as described in its documentation. :::image type="content" source

Ações: 3

## Download from web

Downloads text or a file from the web and stores it.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| URL | No | Text value |  | The web page or file's URL |
| Method | N/A | GET, POST | GET | Specify how to retrieve a website's information. GET should be used when all information needed is in the URL, and POST to enter more information (passwords, etc.) |
| Post parameters | No | Datatable |  | The POST parameters in the form of a datatable with two columns |
| Save response | N/A | Get text into variable (for web pages), Save to disk (for files) | Get text into variable (for web pages) | Specify how the returned data will be saved |
| File name | N/A | Keep original file name (specify only destination folder), Specify full path (d… | Keep original file name (specify only destination folder) | Specify whether to keep the original file name of the downloaded file or specify a new name |
| Destination folder | No | Folder |  | The folder where the file returned from the web server will be saved |
| Destination file path | No | File |  | The full path (folder plus filename) where the file returned by the web server will be stored |
| Connection timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before giving up |
| Follow redirection | N/A | Boolean value | True | Specify whether to allow the web server to redirect you to another web page or website |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all cookies created by similar actions during this automation |
| User agent | Yes | Text value | Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21… | Specify which browser identity to be seen as. Some web servers won't allow access unless a browser identity is chosen |
| Encoding | N/A | Auto - detect, IBM037: IBM EBCDIC (US-Canada), IBM437: OEM United States, IBM50… | Auto - detect | The encoding used for the web page. If the Auto-detect option is chosen, the encoding to be used will be specified by the web server |
| Accept untrusted certificates | N/A | Boolean value | False | Specify whether untrusted certificates will be accepted |
| Use credentials | N/A | Boolean value | False | Specify whether the web server requires authentication. This property refers to HTTP authentication (that is, when the browser displays a popup window asking for user name and password) |
| User name | No | Text value |  | The user name for the web server |
| Password | No | Direct encrypted input or Text value |  | The password for the web server |

Produz: `DownloadedFile` (File), `WebPageText` (Text value)

Exceções: Directory doesn't exist; Download from web error

## Invoke SOAP web service

Invokes a method from a SOAP web service.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Endpoint | No | Text value |  | The endpoint of the web service |
| Custom headers | Yes | Text value |  | The custom headers to be included in the request that will be sent to the web service |
| Request body | No | Text value |  | The body of the request that will be sent to the web service |
| Connection timeout | No | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server |
| Follow redirection | N/A | Boolean value | True | Specify whether to allow the web server to redirect you to another web service |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all cookies previously created by similar actions during this flow |
| Fail on error status | N/A | Boolean value | False | Specify whether the responses of the invoked web service that denote errors will be processed as if they were normal responses (suppressing all exceptions) or will result in the related exceptions |
| User agent | No | Text value | Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21… | Specify which browser identity to be seen as. Some web servers won't allow access unless a browser identity is chosen |
| User agent | Yes | Text value | Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21… | Specify which browser identity to be seen as. Some web servers won't allow access unless a browser identity is chosen |
| Encoding | N/A | Auto - detect, IBM037: IBM EBCDIC (US-Canada), IBM437: OEM United States, IBM50… | Auto - detect | The encoding used for the web service response. If the auto-detect option is chosen, the encoding to be used will be specified by the web service |
| Accept untrusted certificates | N/A | Boolean value | False | Specify whether untrusted certificates will be accepted |
| HTTP Authentication | N/A | Boolean value | False | Specify whether the web server requires HTTP authentication (that is, the browser displays a popup window asking for a username and password) |
| User name | No | Text value |  | The user name for the web server |
| Password | No | Direct encrypted input or Text value |  | The password for the web server |
| Trim whitespaces | N/A | Boolean value | True | Enable this option to trim the whitespace at the end of the request body of the web service response |

Produz: `SoapServiceResponseHeaders` (List of Text values), `SoapServiceResponse` (Text value), `StatusCode` (Numeric value)

Exceções: Invoke SOAP service error; Invalid header in custom headers

## Invoke web service

Invokes a web service by sending data and stores the response text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| URL | No | Text value |  | The web service's URL |
| Method | N/A | GET, POST, CONNECT, HEAD, PUT, DELETE, OPTIONS, TRACE, PATCH | GET | The HTTP method to be used to invoke the web service |
| Accept | Yes | Text value | application/xml | The acceptable content type for the response of the web service |
| Custom headers | Yes | Text value |  | The custom headers to be included in the request that will be sent to the web service |
| Upload attachments | N/A | Boolean value | False | Specify whether the web service will include files to upload |
| Content type | Yes | Text value | application/xml | The content type of the request that will be sent to the web service |
| Request body | Yes | Text value |  | The body of the request that will be sent to the web service |
| Attachments | N/A | Attachments | No attachments selected | Select the attachments that will be added to the web request. You can only choose one of the two attachment types (File or Binary). |
| Attach | N/A | File, Binary | File | The type of the attachments that will be sent by the web service |
| Save response | N/A | Get text into variable (for web pages), Save to disk (for files) | Get text into variable (for web pages) | Specify how the returned data will be saved |
| File name | N/A | Keep original file name (specify only destination folder), Specify full path (d… | Keep original file name (specify only destination folder) | Specify whether to keep the original file name of the downloaded file or specify a new name |
| Destination folder | No | Folder |  | The folder where the file returned by the web service will be saved |
| Destination file path | No | File |  | The full path (folder plus filename) where the file returned by the web service will be stored |
| Connection timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before giving up |
| Follow redirection | N/A | Boolean value | True | Specify whether to allow the web server to redirect you to another web service |
| Clear cookies | N/A | Boolean value | False | Specify whether to clear all cookies created by similar actions during this automation before this action |
| Fail on error status | N/A | Boolean value | False | Specify whether the responses of the invoked web service that denote errors will be processed as if they were normal responses (suppressing all exceptions) or will result in the related exceptions |
| Encode request body | N/A | Boolean value | True | Specify whether the body of request should be URL-encoded before invoking |
| User agent | Yes | Text value | Mozilla/5.0 (Windows; U; Windows NT 5.1; en-US; rv:1.8.1.21… | Specify which browser identity to be seen as. Some web servers won't allow access unless a browser identity is chosen |
| Encoding | N/A | Auto - detect, IBM037: IBM EBCDIC (US-Canada), IBM437: OEM United States, IBM50… | Auto - detect | The encoding used for the web service response. If the auto-detect option is chosen, the encoding to be used will be specified by the web service |
| Accept untrusted certificates | N/A | Boolean value | False | Specify whether untrusted certificates will be accepted |
| HTTP Authentication | N/A | Boolean value | False | Specify whether the web server requires authentication. This property refers to HTTP authentication (that is, when the browser displays a popup window asking for user name and password) |
| User name | No | Text value |  | The user name for the web server |
| Password | No | Direct encrypted input or Text value |  | The password for the web server |
| Trim whitespaces | N/A | Boolean value | True | Enable this to trim the whitespaces at the end of the request body of the web service response |

Produz: `WebServiceResponseHeaders` (List of Text values), `DownloadedFile` (File), `WebServiceResponse` (Text value), `StatusCode` (Numeric value)

Exceções: Invoke web service error; Directory doesn't exist; Invalid header in custom headers
