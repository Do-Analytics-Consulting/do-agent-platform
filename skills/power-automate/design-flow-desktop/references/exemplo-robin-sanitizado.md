# Exemplo Robin sanitizado

O responsável relatou que conferiu no PAD a colagem de exemplos Robin, incluindo este formato simples. O resultado esperado ao executar as três ações abaixo é a mensagem `2 x 3 = 6`; a conferência relatada não registra o resultado observado dessa execução nem valida outros fluxos ou seletores.

1. Crie um fluxo vazio e abra o subfluxo **Main**.
2. Copie somente o conteúdo do bloco para a área de ações do PAD.
3. Confira as três ações no designer e execute este exemplo.

```text
SET Numero TO 2
SET Resultado TO Numero * 3
Display.ShowMessageDialog.ShowMessage Title: $'''Teste PAD''' Message: $'''2 x 3 = %Resultado%''' Icon: Display.Icon.None Buttons: Display.Buttons.OK DefaultButton: Display.DefaultButton.Button1 IsTopMost: False ButtonPressed=> ButtonPressed
```

Este exemplo não usa UI. Fluxos com UI precisam trazer as ações e o `[ControlRepository][PowerAutomateDesktop]` completo no mesmo bloco, extraído de uma captura no PAD dos elementos usados. Seletor, aplicativo e caminho de teste são placeholders até calibração humana. Registre separadamente se a colagem criou ações e elementos, quais correções foram feitas no designer e qual foi o resultado da execução; não reutilize o repositório de outro fluxo sem nova captura e teste.
