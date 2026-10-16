# Referência de ações do Power Automate Desktop

Gerada a partir do Microsoft Learn (repositório MicrosoftDocs/power-automate-docs, branch main). Nomes são os de exibição; os identificadores Robin (`Modulo.Acao`) não constam na documentação.

| Grupo | Arquivo | Ações |
| --- | --- | --- |
| Access actions | [access.md](access.md) | 5 |
| Active Directory actions | [activedirectory.md](activedirectory.md) | 15 |
| AI Builder actions (preview) | [aibuilder.md](aibuilder.md) | 1 |
| AWS actions | [aws.md](aws.md) | 15 |
| Azure actions | [azure.md](azure.md) | 20 |
| Clipboard actions | [clipboard.md](clipboard.md) | 3 |
| Cloud connectors as Power Automate for desktop actions | [cloudconnectors.md](cloudconnectors.md) | 0 |
| CMD session actions | [cmd.md](cmd.md) | 5 |
| Cognitive actions | [cognitive.md](cognitive.md) | 0 |
| Compression actions | [compression.md](compression.md) | 2 |
| Conditional actions | [conditionals.md](conditionals.md) | 6 |
| Cryptography actions | [cryptography.md](cryptography.md) | 8 |
| Custom actions | [custommodule.md](custommodule.md) | 0 |
| CyberArk actions | [cyberark.md](cyberark.md) | 1 |
| Database actions | [database.md](database.md) | 5 |
| Date time actions | [datetime.md](datetime.md) | 3 |
| Message boxes actions | [display.md](display.md) | 7 |
| Email actions | [email.md](email.md) | 3 |
| Excel actions | [excel.md](excel.md) | 41 |
| Exchange Server actions | [exchange.md](exchange.md) | 4 |
| File actions | [file.md](file.md) | 16 |
| Flow control actions | [flowcontrol.md](flowcontrol.md) | 14 |
| Folder actions | [folder.md](folder.md) | 10 |
| FTP | [ftp.md](ftp.md) | 15 |
| Google cognitive actions | [googlecognitive.md](googlecognitive.md) | 9 |
| IBM cognitive actions | [ibmcognitive.md](ibmcognitive.md) | 5 |
| Log message action | [logging.md](logging.md) | 1 |
| Loop actions | [loops.md](loops.md) | 5 |
| Microsoft cognitive actions | [microsoftcognitive.md](microsoftcognitive.md) | 8 |
| Mouse and keyboard actions | [mouseandkeyboard.md](mouseandkeyboard.md) | 12 |
| OCR actions | [ocr.md](ocr.md) | 4 |
| Office 365 Outlook | [office365outlook.md](office365outlook.md) | 2 |
| Outlook actions | [outlook.md](outlook.md) | 7 |
| PDF actions | [pdf.md](pdf.md) | 5 |
| Power Automate environment actions | [powerautomateenvironment.md](powerautomateenvironment.md) | 1 |
| Power Automate secret variables actions | [powerautomatesecretvariables.md](powerautomatesecretvariables.md) | 1 |
| Run desktop flow action | [runflow.md](runflow.md) | 1 |
| SAP automation actions | [sap.md](sap.md) | 11 |
| Scripting actions | [scripting.md](scripting.md) | 8 |
| Windows services actions | [services.md](services.md) | 6 |
| SharePoint | [sharepoint.md](sharepoint.md) | 2 |
| System actions | [system.md](system.md) | 8 |
| Terminal emulation actions | [terminalemulation.md](terminalemulation.md) | 8 |
| Testing actions | [testing.md](testing.md) | 2 |
| Text actions | [text.md](text.md) | 20 |
| UI automation actions | [uiautomation.md](uiautomation.md) | 33 |
| Variables actions | [variables.md](variables.md) | 36 |
| HTTP actions | [web.md](web.md) | 3 |
| Browser automation actions | [webautomation.md](webautomation.md) | 25 |
| Word actions | [word.md](word.md) | 8 |
| Work queues actions | [workqueues.md](workqueues.md) | 7 |
| Workstation actions | [workstation.md](workstation.md) | 13 |
| XML actions | [xml.md](xml.md) | 10 |
| Power Platform actions | [power-platform.md](power-platform.md) | 1 |
| Trigger actions | [triggers.md](triggers.md) | 1 |

Total: 462 ações em 55 grupos (460 extraídas por script de 53 arquivos; `power-platform` e `triggers` lidos pelo site).

## Cobertura e limites

- Fonte principal: espelho público `MicrosoftDocs/power-automate-docs`, branch `main`. As páginas do site são mais novas (por exemplo, `power-platform` de 12/10/2026 e `web` de 24/09/2026 contra 01/2025 no espelho), então o espelho pode não ter ações ou parâmetros recentes. Antes de transformar em skill, reconferir os grupos críticos no site.
- Quatro arquivos do espelho não estão no índice do site: `access`, `cognitive`, `office365outlook`, `testing`. Foram mantidos.
- `cloudconnectors` e `custommodule` não definem ações próprias; descrevem o mecanismo.
- Colunas muito longas (listas de codificação, teclas) são truncadas com `…`. O texto completo está no site.
- A documentação traz nomes de exibição, não identificadores Robin (`WebAutomation.LaunchEdge.LaunchEdgeWithDriver`). Para gerar Robin é preciso mapear nome → identificador, por exemplo pelas evidências do designer em `.tools/evidence/` ou por exportações do PAD.

## Conectores de nuvem

As ações dos 11 conectores exibidos por padrão (Teams, Outlook 365, SharePoint, OneDrive, Excel Online, Dataverse e outros) estão em [../pad-connectors/INDEX.md](../pad-connectors/INDEX.md).
