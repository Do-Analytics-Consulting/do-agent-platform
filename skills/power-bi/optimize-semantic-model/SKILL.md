---
name: optimize-semantic-model
description: Aplica correção de tamanho/performance de modelo semântico a partir de achado do inspect-semantic-model — cardinalidade, tipo de dado, storage mode, agregação. Use quando já se sabe a causa (coluna grande, refresh lento) e precisa corrigir.
---

# Optimize Semantic Model

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de otimizar.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Confirmar que já existe diagnóstico (`inspect-semantic-model`) apontando a causa — não otimizar às cegas.
4. Aplicar a correção mapeada abaixo pro tipo de achado.
5. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
6. Bloquear destruição ou produção até aprovação humana.
7. Encaminhar itens fora do escopo por handoff.
8. Limitar mudanças à camada semântica; preservar páginas, visuais, temas, bookmarks e backgrounds.

## Cardinalidade domina tamanho, não o tipo de dado

Custo de dicionário de uma coluna escala com número de valor distinto, não com o tipo. Reduzir cardinalidade é a alavanca #1.

- **Split datetime** em `Date` (baixa cardinalidade) + `Time` (≤86.400) — datetime combinado pode ter 1 valor distinto por linha de fato, pior caso possível.
- **Remover ou dividir chave de alta cardinalidade** (GUID, ID de transação) não usada pra filtro — esconder ou remover de vez.
- **Tipo de dado**: inteiro (`Int64`) pra chave/contagem; **Fixed Decimal** pra moeda; **evitar Float/Double** — comprime mal e quebra igualdade exata. Arredondar pra precisão que o negócio usa de verdade (2 casas pra moeda).
- **Remover coluna/tabela não usada antes de publicar** — cada coluna custa memória e tempo de refresh.

## Storage mode

- **Import por default.** DirectQuery só quando: volume excede memória, freshness quase-real-time é exigida, ou governança proíbe copiar dado.
- **Dual** pra dimensão em modelo composto que faz join com fato DirectQuery na mesma fonte.
- **Hybrid** (Import + partição DirectQuery) pra fato onde histórico é frio mas a fatia mais recente precisa ser live.
- **Agregação definida pelo usuário**: pré-computa resumo pro grão de query mais comum. Regra prática: tabela de agregação pelo menos 10x menor que a base — transforma fato DirectQuery de bilhão de linha em query sub-segundo.

## Push de transformação upstream

Fonte > view SQL > Power Query > coluna calculada DAX > medida DAX. Cada passo pra direita é mais lento e menos reutilizável — mover lógica pra esquerda sempre que possível.

Para fontes com consulta dobrável, confirmar query folding antes e depois da alteração; uma transformação aparentemente pequena pode fazer o refresh baixar e processar muito mais dado localmente. Para Direct Lake, investigar primeiro tamanho do modelo, fallback, capacidade e padrão de consulta: não aplicar recomendação de Import ou DirectQuery por analogia.

## Critério de aceite

Definir baseline reproduzível (consulta, filtros, cold/warm cache quando aplicável, tamanho e tempo de refresh) antes da mudança. Aceitar somente se a métrica-alvo melhora sem regressão de resultado, RLS ou refresh; caso contrário, reverter a hipótese e registrar o achado.

## Anti-padrões — o que causou o problema, geralmente

- Coluna calculada fazendo trabalho de medida (`SUMX` numa coluna) ou trabalho de Power Query (limpeza de string, merge).
- Importar toda coluna "por via das dúvidas".
- Chave string/GUID de relacionamento em vez de surrogate inteiro.
- Float em coluna de moeda.

Medir tamanho/tempo antes e depois de qualquer mudança — sem isso a "otimização" é palpite, não medição.

## Entrada

Achado do `inspect-semantic-model` (coluna/medida/tabela específica apontada como causa), contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Modelo corrigido, comparação antes/depois (tamanho, tempo de query), testes confirmando que nada quebrou rio abaixo, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em correção de performance/tamanho a partir de diagnóstico existente — não diagnostica do zero (`inspect-semantic-model`). Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.

## Fontes

SQLBI — *Optimizing High Cardinality Columns in VertiPaq*, *Data Import Best Practices*. Microsoft Learn — *Table Storage Mode*, *Composite model guidance*, [incremental refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/incremental-refresh-overview).
