# Clipboard actions

Fonte: https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/clipboard

Use the Clipboard actions to manipulate or extract the contents of your machine's clipboard. To retrieve the contents of the clipboard and store them in a variable, use the **Get clipboard text** action. To change the text of the clipboard, use the **Set clipboard text** action. The following example uses a variable to set the current date and time on the clipboard. :::image type="content" source="media\clipboard\set-clipboard-text-example.png" alt-text="Screenshot of the Set clipboard text action."::: To clear the clipboard, use the **Clear clipboard contents** action.

Ações: 3

## Get clipboard text

Gets clipboard text.

Produz: `ClipboardText` (Text value)

Exceções: Can't retrieve clipboard contents

## Set clipboard Text

Sets clipboard text.

| Parâmetro | Opcional | Aceita | Padrão | Descrição |
| --- | --- | --- | --- | --- |
| Clipboard text | No | Text value |  | The text to set to the clipboard |

Exceções: Can't set clipboard contents

## Clear clipboard contents

Clears clipboard contents.
