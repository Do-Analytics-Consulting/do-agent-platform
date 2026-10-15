# IBM cognitive actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/ibmcognitive

IBM cognitive services are machine learning algorithms that use artificial intelligence to perform complex operations, such as language tone analysis and visual recognition. Desktop flows enable you to use these services through the IBM cognitive actions. All IBM cognitive actions require an API key that you can create and manage through the IBM Cloud console. Additionally, they require the release date of the used API and the service endpoint location. :::image type="content" source="media/ibm-cognitive/translate-action.png" alt-text="Screenshot of the Translate action.":::

Ações: 5

## Convert document

Invokes the IBM service named 'Convert Document'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Username | No | Text value |  | The username to be used for this call |
| Password | No | Direct encrypted input or Text value |  | The password to use for this call |
| Version date | No | Text value |  | The release date of the API to use |
| File path | No | File |  | The path to the file to analyze |
| Mime type | N/A | text/html, text/xhtml+xml, application/pdf, application/msword, application/vnd… | text/html | The MIME type of the file |
| Conversion target | N/A | Answer units, Normalized HTML, Normalized text | Answer units | The output format of the conversion |
| Answer units | Yes | Text value |  | The heading levels as a comma-separated string |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Request timeout expired; Failed to Invoke cognitive services

## Translate

Invokes the IBM service named 'Translate'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The API key to use for this call |
| Version date | No | Text value |  | The release date of the API to use |
| Service endpoint location | N/A | US South, US East, Europe, Australia, Japan, UK, Korea | US East | The account's service location. Can be seen through IBM "Manage" in the resources section |
| Instance ID | No | Text value |  | The Instance ID of the service. |
| Translate mode | N/A | Model ID, Source and target | Model ID | Specify the mode to be used for this call |
| Model ID | No | Text value |  | The unique model_id of the translation model that will be used to translate the text |
| Source | No | Text value |  | The source language of the text |
| Target | No | Text value |  | The translation target language in 2 or 5 letter language code |
| Text | No | List of Text values |  | The text to send or list of words to be separately translated |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Request timeout expired; Failed to Invoke cognitive services

## Identify language

Invokes the IBM service named 'Identify Language'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The API key to use for this call |
| Version date | No | Text value |  | The release date of the API to use |
| Service endpoint location | N/A | US South, US East, Europe, Australia, Japan, UK, Korea | US East | The account's service location. Can be seen through IBM "Manage" in the resources section |
| Instance ID | No | Text value |  | The Instance ID of the service. |
| Text | No | Text value |  | The text to analyze |
| Content type | Yes | Text value | text/plain | The format of the requested values |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Request timeout expired; Failed to Invoke cognitive services

## Analyze tone

Invokes the IBM service named 'Analyze Tone'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The API key to use for this call |
| Version date | No | Text value |  | The release date of the API to use |
| Service endpoint location | N/A | US South, US East, Europe, Australia, Japan, UK, Korea | US East | The account's service location. Can be seen through IBM "Manage" in the resources section |
| Instance ID | No | Text value |  | The Instance ID of the service. |
| Provide text | N/A | From text, From file | From text | Specify how the text to be analyzed will be provided |
| Text | No | Text value |  | The text to analyze |
| File path | No | File |  | The path to the file to analyze |
| Content type | N/A | text/plain, text/html, application/json | text/plain | The content type of the text that will be sent |
| Tones | Yes | Text value |  | The tone with which the results will be filtered (optional) |
| Sentences | Yes | Text value |  | Specify whether to remove the sentence analysis |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Request timeout expired; Failed to Invoke cognitive services

## Classify Image

Invokes the IBM service named 'Classify Image'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The API key to use for this call |
| Version date | No | Text value |  | The release date of the API to use |
| Service endpoint location | N/A | US South, Europe, Korea | US South | The account's service location. Can be seen through IBM "Manage" in the resources section |
| Instance ID | No | Text value |  | The Instance ID of the service. |
| Provide image | N/A | From file, From GCS | From file | Specify how the image will be provided |
| Image file path | No | File |  | The path to the image to be analyzed |
| Image URL | No | Text value |  | The URL of the image to be analyzed |
| Owners | Yes | Text value | me | The classifiers to be used as a comma separated list |
| Classifier IDs | Yes | Text value | default | The classifier Ids to be used as a comma separated list |
| Threshold | Yes | Text value |  | The minimum score a class must have to be displayed in the response as a floating value |
| Language | Yes | Text value |  | The language of the output |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Request timeout expired; Failed to Invoke cognitive services
