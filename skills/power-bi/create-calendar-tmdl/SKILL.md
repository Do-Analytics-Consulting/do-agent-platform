---
name: create-calendar-tmdl
description: Cria a tabela Date obrigatória (contígua, marcada como date table), pré-requisito de todo create-time-intelligence. Use quando o modelo não tem tabela Date, ou tem Auto Date/Time ligado no lugar de uma real.
---

# Create Calendar TMDL

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de criar a tabela Date.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Confirmar range de data necessário (cobrir toda a fato, sem gap), convenção fiscal e papéis de data antes de criar a tabela.
4. Criar a tabela, validar sua coluna de data e marcar como date table quando o modelo usar a experiência clássica de time intelligence; revisar Auto Date/Time para evitar hierarquias ocultas concorrentes.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff (medida de time intelligence em si → `create-time-intelligence`).
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Requisitos (não-negociáveis)

- **Definir explicitamente a estratégia de papéis.** Duplicar a dimensão Date (Order Date, Ship Date) permite filtros simultâneos e simplifica medidas; uma Date compartilhada com relação inativa e `USERELATIONSHIP` reduz objetos quando o papel alternativo é pontual. Registrar a decisão e não misturar os dois padrões sem necessidade.
- Coluna de data com valor único, não-nulo, sem gap, cobrindo ano completo (1 jan – 31 dez) do range da fato.
- **Auto Date/Time desligado globalmente** em modelos governados (File → Options → Data Load) — ele cria tabelas ocultas por coluna e aumenta o risco de autor usar hierarquia ou filtro diferente da Date explícita; não altera por si só o relacionamento da Date explícita.
- Calendário fiscal: adicionar coluna `FiscalYear`/`FiscalQuarter`/`FiscalMonth`, manter a chave de data como tipo `date` real.

## Criar a tabela

Via `CALENDAR(<data-inicial>, <data-final>)` (ou `CALENDARAUTO()` apenas quando seu comportamento foi revisado) como tabela calculada, cobrindo todo o range da fato. Antes de marcar, verificar unicidade, nulos, contiguidade, tipo `date`/`datetime` e anos completos. A marcação torna a intenção explícita e habilita validações do modelo; o resultado de uma medida também depende do relacionamento ativo e da coluna usada no filtro.

Tabela/coluna calculada **não materializa sozinha na criação** — precisa de refresh (`Calculate` ou `Full`) antes de qualquer medida contra ela funcionar; até lá, retorna "no data".

## Entrada

Range de data necessário (cobrindo a fato), calendário fiscal ou gregoriano, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Tabela Date criada, marcada, com refresh confirmado (`Calculate`), teste validando contiguidade/sem gap, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em criar a tabela Date — não escreve medida de time intelligence (`create-time-intelligence`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — [Implement time-based calculations](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-time-intelligence), *Design guidance for date tables*, *Auto date/time guidance*.
