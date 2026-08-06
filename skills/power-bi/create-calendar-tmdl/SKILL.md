---
name: create-calendar-tmdl
description: Cria a tabela Date obrigatória (contígua, marcada como date table), pré-requisito de todo create-time-intelligence. Use quando o modelo não tem tabela Date, ou tem Auto Date/Time ligado no lugar de uma real.
---

# Create Calendar TMDL

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de criar a tabela Date.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Confirmar range de data necessário (cobrir toda a fato, sem gap) antes de criar a tabela calculada.
4. Criar a tabela, marcar como date table, desligar Auto Date/Time global.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff (medida de time intelligence em si → `create-time-intelligence`).
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Requisitos (não-negociáveis)

- 1 tabela Date contígua **por papel** (Order Date, Ship Date = tabelas separadas, não a mesma reusada com `USERELATIONSHIP`).
- Coluna de data com valor único, não-nulo, sem gap, cobrindo ano completo (1 jan – 31 dez) do range da fato.
- **Auto Date/Time desligado globalmente** (File → Options → Data Load) — ligado, cada coluna de data ganha mini-calendário oculto próprio, quebra filtro compartilhado entre fatos.
- Calendário fiscal: adicionar coluna `FiscalYear`/`FiscalQuarter`/`FiscalMonth`, manter a chave de data como tipo `date` real.

## Criar a tabela

Via `CALENDAR(<data-inicial>, <data-final>)` (ou `CALENDARAUTO()` se o range não for conhecido de antemão) como tabela calculada, cobrindo todo o range da fato. Marcar como date table logo em seguida — sem isso, `SAMEPERIODLASTYEAR`/`DATESYTD` não funcionam corretamente mesmo com a coluna certa presente.

Tabela/coluna calculada **não materializa sozinha na criação** — precisa de refresh (`Calculate` ou `Full`) antes de qualquer medida contra ela funcionar; até lá, retorna "no data".

## Entrada

Range de data necessário (cobrindo a fato), calendário fiscal ou gregoriano, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Tabela Date criada, marcada, com refresh confirmado (`Calculate`), teste validando contiguidade/sem gap, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em criar a tabela Date — não escreve medida de time intelligence (`create-time-intelligence`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

Microsoft Learn — *Design guidance for date tables*, *Auto date/time guidance*.
