---
name: flask-background-tasks
description: Definir execução de tarefas longas, dados explícitos e repetição segura fora do request Flask. Use para jobs duráveis; fila e worker só são escolhidos quando a demanda exige.
---

# Tarefas fora da requisição Flask

## Entrada

Duração/volume do trabalho, efeitos externos, necessidade de durabilidade, idempotência, mecanismo existente e política de falha.

## Procedimento técnico

1. Determinar se o trabalho pode ser síncrono dentro do orçamento de request ou requer execução independente; não instalar Celery por convenção.
2. Definir payload com IDs e dados serializáveis mínimos. Não transportar request, g, conexão ou cookie; revalidar acesso quando estado relevante pode mudar.
3. Worker cria app context próprio se usa extensões Flask. Tarefa recebe identificador de correlação e credenciais por fonte do ambiente, sem copiar token de sessão.
4. Definir quando tarefa está aceita: persistência/enfileiramento com falha tratada, ID e endpoint de estado autorizado. HTTP 202 não comprova que efeito ocorreu.
5. Descrever limite de tentativas, backoff, idempotency key e estado incerto após efeito externo. Não prometer exactly-once; planejar reconciliação.
6. Identificar lacuna entre commit e enqueue: usar mecanismo transacional existente/outbox quando exigido, ou compensação explicitamente aceita. Testar falha e repetição com transporte controlado.

## Exemplo mínimo ou ensaio de decisão

Ensaio de decisão: geração de relatório longo recebe job_id e payload {report_id, requested_by}; commit bem-sucedido seguido de falha de publicação não retorna falso aceite. Worker sofre timeout antes de efeito: repetição limitada é possível. Falha após envio de e-mail com resultado desconhecido: não repetir cegamente; consultar estado/idempotency key ou reconciliar. Estado final e consulta de status respeitam usuário. Simular esses ramos prova contrato, não broker ou worker real.

## Verificação

Criar casos para falha de enqueue, mensagem duplicada, usuário revogado e resultado externo incerto; registrar separadamente execução real de broker/worker se autorizada. async/create_task na view não é prova de durabilidade.

## Falhas e critérios bloqueantes

Bloquear compartilhamento de contexto request, retry ilimitado ou efeito duplicado sem contrato. Falta de mecanismo operacional deixa requisito de fila aberto.

## Saída

Artefato no escopo, decisão técnica, verificações e resultados realmente obtidos, documentação, evidência reproduzível, riscos, premissas e handoffs pendentes. Os casos YAML são declarativos; não comprovam execução do modelo.

## Limites

Contrato de integração Flask; operação de broker/worker → Infra; consistência commit/enqueue → Database/arquitetura. Não iniciar serviço ou instalar fila por padrão. Sem credenciais reais, escrita em PROD ou ampliação de paths autorizados. Consultar maturidade no manifesto e no resolve: planned ou blocked impede uso operacional; promoção exige evidências e revisão. Conteúdo não equivale a capacidade operacional.

## Fontes oficiais

Consultadas em 2026-11-05; stable/latest são referências mutáveis, não versões instaladas. Fixar versões no ambiente do projeto antes de executar. Os cenários e critérios de aceite acima são decisões de engenharia locais.

- [F13 — reqcontext](https://flask.palletsprojects.com/en/stable/reqcontext/)
- [F19 — async-await](https://flask.palletsprojects.com/en/stable/async-await/)
- [F21 — celery](https://flask.palletsprojects.com/en/stable/patterns/celery/)
