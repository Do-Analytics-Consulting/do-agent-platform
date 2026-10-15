# Conectores de nuvem disponíveis no PAD Desktop

Os 11 conectores que o PAD mostra por padrão no painel de ações (ver [cloudconnectors.md](../pad-actions/cloudconnectors.md)). Gerado a partir das páginas do Microsoft Learn (https://learn.microsoft.com/en-us/connectors/), que são geradas dos swaggers dos conectores e portanto trazem **todas** as operações do conector, não só as que o PAD expõe.

| Conector | Arquivo | Ações |
| --- | --- | --- |
| Microsoft Teams | [teams.md](teams.md) | 109 |
| Office 365 Outlook | [office365.md](office365.md) | 85 |
| SharePoint | [sharepointonline.md](sharepointonline.md) | 56 |
| OneDrive | [onedrive.md](onedrive.md) | 28 |
| OneDrive for Business | [onedriveforbusiness.md](onedriveforbusiness.md) | 25 |
| OneNote (Business) | [onenote.md](onenote.md) | 9 |
| Excel Online (Business) | [excelonlinebusiness.md](excelonlinebusiness.md) | 16 |
| Word Online (Business) | [wordonlinebusiness.md](wordonlinebusiness.md) | 3 |
| Microsoft Forms | [microsoftforms.md](microsoftforms.md) | 2 |
| RSS | [rss.md](rss.md) | 1 |
| Microsoft Dataverse | [commondataserviceforapps.md](commondataserviceforapps.md) | 29 |

## Limites

- **Dataverse no PAD:** só 11 operações são suportadas em fluxos desktop (adicionar, excluir, baixar arquivo, obter por ID, listar, ação vinculada, ação não vinculada, relacionar, desrelacionar, atualizar, carregar arquivo; todas na variante "selected environment"). `commondataserviceforapps.md` lista todas as operações do conector, inclusive as não suportadas. Conferir contra a lista da página [Cloud connectors](https://learn.microsoft.com/en-us/power-automate/desktop-flows/actions-reference/cloudconnectors).
- **Gatilhos** ficam de fora: desktop usa só ações. Operações marcadas `[DEPRECATED]` foram mantidas.
- **Tipo `dynamic`:** vários corpos (por exemplo `Post message in a chat or channel`, parâmetro `body`) são objetos cujo esquema depende do valor de `poster` e `location`. A tabela não detalha o esquema; ele está no swagger do conector.
- Descrições e colunas longas são truncadas com `…`. O que o PAD realmente exibe pode variar por versão e por locale.
- **Sem identificadores Robin e sem formato de referência de conexão.** O Robin de uma ação de conector depende de referências de conexão do esquema v2; o formato exato só sai de um fluxo criado no designer.
- Fonte: HTML do site em 15/10/2026; reler antes de transformar em skill se a data estiver distante.
