---
name: lakehouse-modeling
description: Organiza dados brutos, validados e consumíveis em lakehouse com contratos de qualidade, replay e linhagem independentes da plataforma.
---

# Lakehouse Modeling

## Decisão

Separar preservação da origem, correção dos registros e produtos de consumo. Use quando fontes heterogêneas, reprocessamento ou múltiplos consumidores justificam camadas; não impor bronze/silver/gold a um caso simples que cabe em um modelo relacional ou warehouse.

## Procedimento

1. Registrar fonte, formato, volume, frequência, atraso permitido, identidade do evento e necessidade de replay.
2. Definir o que cada camada garante: bruto recuperável, dados validados com rejeições rastreáveis e produto com grão e contrato de consumo.
3. Planejar mudanças de schema, duplicatas, eventos atrasados e correções sem perder proveniência; declarar chave e janela de deduplicação.
4. Estabelecer controles entre camadas: população, perdas, rejeições, latência e reconciliação, com dono e ação em falha.
5. Comparar produto gold com warehouse/modelo semântico existente para evitar métricas concorrentes; encaminhar Delta, arquivos, catálogo, jobs e permissões à plataforma escolhida.

## Exemplo de decisão

Pedidos chegam por arquivos diários, alguns repetidos e outros dois dias atrasados. Preservar arquivo e metadados de origem; na camada validada, deduplicar por identificador de evento e versão conforme regra de negócio, mantendo rejeições auditáveis. Um produto de vendas diárias só publica o dia após reconciliar contagem e valor com os eventos aceitos. Reprocessar uma data deve substituir ou corrigir o mesmo resultado, não somá-lo novamente.

## Entregável e aceite

Mapa fonte–camada–produto, contrato de cada transição, regra de replay/atraso, métricas de qualidade e linhagem. Aceitar quando duplicatas e eventos tardios têm resultado determinístico e o produto de consumo reconcilia com a população declarada.

## Limites e referências

Não definir comandos, formato físico ou execução em PROD sem plataforma autorizada. Ver [Databricks: arquitetura medallion](https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion) e [Microsoft Fabric: lakehouse medallion](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture).
