---
name: migration-safety
description: Aplica Migration Safety na Do Analytics. Use quando a demanda envolver migration safety, sua revisão ou evidências.
---

# Migration Safety

## Decisão

Tratar migration como mudança reversível de contrato: cada etapa precisa de precheck, limite de parada, evidência e rollback antes da execução.

## Procedimento

1. Separar expansão, backfill, validação e contração em etapas reversíveis.
2. Definir prechecks de compatibilidade, volume, integridade, espaço, lock e janela.
3. Tornar o backfill retomável e registrar limite de parada e sinais de falha.
4. Validar dados e consumidores antes de contrair; preservar rollback e evidência por etapa.
5. Encaminhar backup, transação, DDL e operação física à tecnologia e ambiente autorizados.

## Entrada

Contrato, mudança pretendida, dependências, volume, janela, riscos e critérios de aceite.

## Saída

Runbook de migration, prechecks, limites de parada, validação, rollback, evidências e aceite.

## Limites

Não executar migration, backup ou DDL sem engine, ambiente e aprovação humana. Não acessar banco, credenciais ou PROD.
