---
name: data-quality
description: Define regras mensuráveis de qualidade com população, limiar, responsável e ação para violações.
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

## Exemplo de regra

Para pedidos confirmados nas últimas 24 horas, medir `pedidos com cliente_id válido / pedidos confirmados`; declarar fuso e horário do recorte, fonte do cadastro e tratamento de pedidos atrasados. Se a relação é obrigatória, a meta proposta é 100%, mas o dono do dado precisa aprovar população, exceções e ação ao falhar. Reportar numerador, denominador, baseline, amostra sanitizada de violações e responsável pela correção; não chamar a regra de aprovada só porque a consulta executou.

## Entrada

Regras, população, frequência, limiar, dono, fontes e classificação de dados.

## Saída

Matriz de qualidade, baseline, exceções, evidências, riscos e plano de ação.

## Limites

Não expor registros sensíveis em evidências nem fazer correção automática em PROD.

## Referências

- [Microsoft Purview Data Quality Rules](https://learn.microsoft.com/en-us/purview/unified-catalog-data-quality-rules): dimensões de completude, atualidade e unicidade; adaptar população e limiar ao contrato do dado.
