# RSS

Fonte: https://learn.microsoft.com/en-us/connectors/rss/

Ações: 1. Gatilhos do conector não estão incluídos (o PAD usa só ações).

## List all RSS feed items

This operation retrieves all items from an RSS feed.

| Parâmetro | Chave | Obrigatório | Tipo | Descrição |
| --- | --- | --- | --- | --- |
| The RSS feed URL | feedUrl | True | string | The RSS feed URL (Example: http://rss.cnn.com/rss/cnn_topstories.rss). |
| since | since |  | string | The date since when RSS feed should be retrieved (Example: 2018-12-29 10:24:05Z). |
| Chosen property will be used to determine which items are n… | sinceProperty |  | string | Chosen property will be used for trigger state. |

Retorna: response array of FeedItem
