# Microsoft Forms

Fonte: https://learn.microsoft.com/en-us/connectors/microsoftforms/

Ações: 2. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## Get form details

This action retrieves the details of a form

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Form Id | form_id | True | string | Unique identifier of the form |

Retorna: Form details Body GetFormDetailsByIdResult

## Get response details

This action retrieves a form response

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| Form Id | form_id | True | string | Unique identifier of the form |
| Response Id | response_id | True | integer | Unique identifier of the response |

Retorna: The outputs of this operation are dynamic.
