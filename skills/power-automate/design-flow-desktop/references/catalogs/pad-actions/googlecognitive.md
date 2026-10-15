# Google cognitive actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/googlecognitive

Google cognitive services allow you to process unstructured data through machine learning and simplify complicated tasks like text analysis and computer vision. You can implement this functionality in your desktop flows using the Google cognitive group of actions. All Google cognitive actions require an API key that authorizes you to use the respective services. You can manage your API keys in the **APIs & services** section of the Cloud Console. :::image type="content" source="media/google-cognitive/analyze-entities-action.png" alt-text="Screenshot of the Analyze entities action.":::

Ações: 9

## Analyze sentiment

Invokes the Google Cloud Natural Language service named 'Analyze Sentiment'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Document type | N/A | Plain text, HTML | Plain text | The type of document to transmit |
| Provide document | N/A | From file, From GCS | From file | Specify whether the document will be provided by a full path or a Google Cloud Storage URI |
| File path | No | File |  | The full path (folder plus filename) of the document to transmit |
| GCS Content URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Language | Yes | Text value |  | The language of the text |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Analyze entities

Invokes the Google Cloud Natural Language service named 'Analyze Entities'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Document type | N/A | Plain text, HTML | Plain text | The type of the document to transmit |
| Provide file | N/A | From file, From GCS | From file | Specify whether the document will be provided by a full path or a Google Cloud Storage URI |
| File path | No | File |  | The full path (folder plus filename) of the document to transmit |
| GCS URL | No | Text value |  | The URI of the document residing on Google Cloud Storage |
| Language | Yes | Text value |  | The language of the text |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Analyze syntax

Invokes the Google Cloud Natural Language service named 'Analyze Syntax'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Document type | N/A | Plain text, HTML | Plain text | The type of document to transmit |
| Provide document | N/A | From file, From GCS | From file | Specify whether the document will be provided by a full path or a Google Cloud Storage URI |
| File path | No | File |  | The full path (folder plus filename) of the document to transmit |
| GCS Content URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Language | Yes | Text value |  | The language of the text |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Label detection

Invokes the Google Cloud Vision service named 'Label Detection'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Provide image | N/A | From file, From GCS | From file | Specify whether the image will be provided by a full path or a Google Cloud Storage URI |
| Image file | No | File |  | The full path (folder plus filename) of the image file to transmit |
| GCS Image URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Landmark detection

Invokes the Google Cloud Vision service named 'Landmark Detection'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Provide image | N/A | From file, From GCS | From file | Specify whether the image will be provided by a full path or a Google Cloud Storage URI |
| Image file path | No | File |  | The full path (folder plus filename) of the image file to transmit |
| GCS Image URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Text Detection

Invokes the Google Cloud Vision service named 'Text Detection'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Provide image | N/A | From file, From GCS | From file | Specify whether the image will be provided by a full path or a Google Cloud Storage URI |
| Image file | No | File |  | The full path (folder plus filename) of the image file to transmit |
| GCS Image URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Logo detection

Invokes the Google Cloud Vision service named 'Logo Detection'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Provide image | N/A | From file, From GCS | From file | Specify whether the image will be provided by a full path or a Google Cloud Storage URI |
| Image file | No | File |  | The full path (folder plus filename) of the image file to transmit |
| GCS Image URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Image properties detection

Invokes the Google Cloud Vision service named 'Image Properties Detection'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Provide image | N/A | From file, From GCS | From file | Specify whether the image will be provided by a full path or a Google Cloud Storage URI |
| Image file | No | File |  | The full path (folder plus filename) of the image file to transmit |
| GCS Image URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired

## Safe search detection

Invokes the Google Cloud Vision service named 'Safe Search Detection'.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| API key | No | Text value |  | The Google Cloud API key to be used for this API call |
| Provide image | N/A | From file, From GCS | From file | Specify whether the image will be provided by a full path or a Google Cloud Storage URI |
| Image file | No | File |  | The full path (folder plus filename) of the image file to transmit |
| GCS Image URI | No | Text value |  | The URI of the image residing on Google Cloud Storage |
| Timeout | Yes | Numeric value | 30 | The time (in seconds) that the agent should wait for a connection to be established with the server, before it fails |

Produz: `JSONResponse` (Custom object), `StatusCode` (Numeric value)

Exceções: Failed to Invoke cognitive services; Request timeout expired
