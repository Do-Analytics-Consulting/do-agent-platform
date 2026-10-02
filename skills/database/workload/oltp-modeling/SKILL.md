---
name: oltp-modeling
description: Modela transações operacionais, invariantes e padrões de leitura/escrita para sistemas OLTP; encaminha implementação física à engine.
---

# OLTP Modeling

## Decisão

Definir o que deve permanecer consistente na mesma transação de negócio, com grão, identidade, relações e concorrência explícitos. Use para fluxos de escrita operacional; histórico analítico agregado pertence a data warehouse ou lakehouse.

## Procedimento

1. Descrever comandos, consultas críticas, volume, concorrência, latência e falhas que o usuário pode repetir.
2. Fixar grão e ciclo de vida das entidades; declarar invariantes que devem valer ao confirmar cada transação.
3. Comparar limites transacionais com efeitos externos: uma escrita local não torna publicação em fila ou chamada remota atômica. Definir reconciliação e idempotência quando o fluxo cruza sistemas.
4. Preferir modelo normalizado para reduzir anomalias de atualização; justificar qualquer redundância com leitura crítica medida e regra de sincronização.
5. Registrar disputa concorrente, ordem de atualização e comportamento esperado em retry. Encaminhar isolamento, locks, índices e DDL à engine escolhida.

## Exemplo de decisão

Ao confirmar pedido com itens, registrar pedido e seus itens como uma unidade: não aceitar pedido confirmado sem itens válidos ou valor reconciliado. Reserva de estoque em outro serviço não é coberta pela transação local; definir estado pendente, chave de idempotência e compensação antes de prometer confirmação imediata. Uma tabela de resumo de vendas não deve ser atualizada no mesmo caminho crítico sem evidência de que o custo atende o SLO.

## Entregável e aceite

Modelo lógico, matriz comando–invariante–transação, exemplos de retry/concorrência, consultas críticas, premissas e handoffs. Aceitar quando cada escrita tem estado válido após sucesso, falha e repetição, e a carga de leitura não degrada a escrita além do limite acordado.

## Limites e referências

Não prescrever nível de isolamento, sintaxe, lock ou operação em PROD sem tecnologia e ambiente confirmados. Ver [Microsoft: OLTP](https://learn.microsoft.com/en-us/azure/architecture/data-guide/relational-data/online-transaction-processing) para características de transações e custo de agregações no sistema operacional.
