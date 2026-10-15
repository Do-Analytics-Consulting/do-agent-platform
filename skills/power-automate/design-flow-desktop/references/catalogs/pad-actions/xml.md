# XML actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/xml

Power Automate provides the capability to use desktop flows to manage XML attributes and elements. To read an XML file, use the **Read XML from file** action. Specify the path or browse for the file, and select one of the encoding options. After selecting a file, use the **Execute XPath expression** action to run an Xpath query. The following example uses a produced variable from the **Read XML from file** action to specify the document. :::image type="content" source="media/xml/xpath-expression-example.png" alt-text="Screenshot of the Execute XPath expression action."::: To retrieve an attrib

Ações: 10

## Read XML from file

Read the contents of an XML file into a variable.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| File path | No | File |  | The file that contains the XML document to read |
| Encoding | N/A | System default, ASCII, Unicode, Unicode big endian, UTF-8 | System default | The encoding used for the specified file |

Produz: `XmlDocument` (XML node)

Exceções: Directory not found; File not found; Failed to read from file; File doesn't contain a valid XML document

## Write XML to file

Write the contents of an XML node variable into a file.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| File path | No | File |  | The file to write the XML document into |
| XML to write | No | Text value |  | The XML node or document to write into the file |
| Encoding | N/A | System default, ASCII, Unicode, Unicode big endian, UTF-8 | System default | The encoding used for the specified file |
| Format XML | N/A | Boolean value | True | Specifies whether to format the XML |
| Indentation per level | Yes | Numeric value | 2 | Specifies by how many spaces to indent each level of the XML |

Exceções: Invalid directory specified; Failed to write XML to file

## Execute XPath expression

Extract values from an XML document based on the provided XPath query.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document to parse | No | Text value |  | The XML as text or a previously defined variable that contains the XML document to parse |
| XPath query | No | Text value |  | The XPath expression to execute against the XML document |
| Get first value only | N/A | Boolean value | False | Specifies whether to retrieve a single value (the first value only) or all the values that match the provided XPath expression |

Produz: `XPathResult` (XML node), `XPathResults` (List of XML nodes)

Exceções: Invalid XML document provided; Invalid XPath expression provided

## Get XML element attribute

Get the value of an attribute of an XML element.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document or XML element to retrieve its attribute |
| XPath query | Yes | Text value |  | The XPath expression to locate the subelement and retrieve its attribute |
| Attribute name | No | Text value |  | The name of the attribute to retrieve its value |
| Get value as | N/A | Text value, Numeric value, Datetime value, Boolean value | Text value | Specifies the data type for the attribute value |

Produz: `XmlAttributeValue` (Boolean value), `XmlAttributeValue` (Datetime), `XmlAttributeValue` (Numeric value), `XmlAttributeValue` (Text value)

Exceções: Invalid XPath expression provided; XPath expression returns no element; Attribute not found in element; Failed to convert attribute value to the requested data type

## Set XML element attribute

Set the value of an attribute of an XML element.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document or XML element to set its attribute |
| XPath query | Yes | Text value |  | The XPath expression to locate the subelement and set its attribute |
| Attribute name | No | Text value |  | The name of the attribute to set its value |
| Attribute value | No | Text value |  | The new value for the attribute |

Exceções: Invalid XPath expression provided; XPath expression returns no element; Failed to set XML attribute

## Remove XML element attribute

Remove an attribute from an XML element.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document or XML element to remove its attribute |
| XPath query | Yes | Text value |  | The XPath expression to locate the subelement and remove its attribute |
| Attribute name | No | Text value |  | The name of the attribute to remove |

Exceções: Invalid XPath expression provided; XPath expression returns no element; Attribute not found in element; Failed to remove XML attribute

## Get XML element value

Get the value of an XML element.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document or XML element to retrieve its value |
| XPath query | Yes | Text value |  | The XPath expression to locate the subelement and retrieve its value |
| Get value as | N/A | Text value, Numeric value, Datetime value, Boolean value | Text value | Specifies the data type for the XML element value |

Produz: `XmlElementValue` (Boolean value), `XmlElementValue` (Datetime), `XmlElementValue` (Numeric value), `XmlElementValue` (Text value)

Exceções: Invalid XPath expression provided; XPath expression returns no element; Failed to convert element value to the requested data type

## Set XML element value

Set the value of an XML element.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document or XML element to retrieve it value |
| XPath query | Yes | Text value |  | The XPath expression to locate the subelement and retrieve its value |
| XML element value | No | Text value |  | The new value for the XML element |

Exceções: Invalid XPath expression provided; XPath expression returns no element; Failed to set element value

## Insert XML element

Insert a new XML element into an XML document.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document to insert the new XML element |
| XPath query | No | Text value |  | The XPath expression to locate the parent XML element and insert the new element into it |
| XML element to insert | No | XML node |  | The new XML element to insert into the XML document |

Exceções: Invalid XPath expression provided; XPath expression returns no element; Failed to insert XML element

## Remove XML element

Remove one or more XML elements from an XML document.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| XML document | No | XML node |  | The XML document that contains the XML element(s) to remove |
| XPath query | No | Text value |  | The XPath expression to locate the element(s) to remove |

Exceções: Invalid XPath expression provided; Failed to remove XML element
