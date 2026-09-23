---
name: data-quality
description: Aplica Data Quality na Do Analytics. Use quando a demanda envolver data quality, sua revisão ou evidências.
---

# Data Quality

## Decisão

Definir qualidade como regras mensuráveis de completude, validade, unicidade, consistência e atualidade, com dono, limiar e ação para violação.

## Procedimento

1. Converter cada regra em métrica, população, frequência, limiar e responsável.
2. Separar prevenção no modelo de detecção posterior e reconciliação entre fontes.
3. Registrar baseline, exceções aprovadas, severidade e procedimento de correção.
4. Não apagar, corrigir ou conectar dados sem autorização; propor evidência e handoff.
5. Sem engine, não gerar consulta ou DDL; fornecer regra lógica e critérios de validação.

## Entrada

Regras, população, frequência, limiar, dono, fontes e classificação de dados.

## Saída

Matriz de qualidade, baseline, exceções, evidências, riscos e plano de ação.

## Limites

Não expor registros sensíveis em evidências nem fazer correção automática em PROD.
