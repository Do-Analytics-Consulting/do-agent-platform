---
name: fabric-medallion
description: Projetar e revisar arquiteturas Bronze, Silver e Gold no Microsoft Fabric com contratos, promoção por qualidade, idempotência, lineage, ownership e serving. Usar para definir responsabilidades e gates entre camadas de Lakehouse ou workspaces. Não usar para impor três cópias físicas em todo projeto nem para substituir modelagem dimensional ou semântica.
---

# Fabric Medallion

## Fluxo obrigatório

1. Confirmar produto de dado, consumidores, fontes, classificação, latência, retenção, ownership e ambiente.
2. Definir a responsabilidade de cada camada e o contrato de entrada/saída antes de criar objetos.
3. Escolher schemas, Lakehouses ou workspaces conforme isolamento e lifecycle; não reproduzir camadas por dogma.
4. Aplicar os gates em [references/layer-gates.md](references/layer-gates.md) e registrar lineage físico e lógico.
5. Projetar carga inicial, incremental, late-arriving data, correção histórica e replay.
6. Validar reconciliação e consumidores antes de promover; falha de gate bloqueia a camada seguinte.

## Invariantes

- Bronze preserva conteúdo e metadados recebidos; transformação destrutiva não pertence à origem auditável.
- Silver tipa, padroniza, deduplica e aplica regras técnicas com rejeições explicáveis.
- Gold publica entidades, fatos, dimensões ou agregações com definição de negócio, owner e SLA.
- Cada materialização precisa justificar custo, retenção e responsabilidade.
- Shortcut pode expor uma camada, mas não substitui materialização necessária para contrato e isolamento.

## Evidência mínima

Mapa de camadas, contratos, regras de promoção, contagem origem/destino/rejeição, watermark, lineage, owner, SLA, testes de replay e riscos.

## Entrada

Objetivo, contexto do cliente, ambiente, domínios e fontes autorizados, camadas existentes, contratos de dados, regras de qualidade, consumidores, retenção e critérios de aceite.

## Saída

Desenho ou contrato Medallion versionável, testes de promoção e reconciliação, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar layout Delta a `fabric-lakehouse`, transformação a `fabric-notebooks`/`fabric-dataflow-gen2`, serving dimensional a `fabric-warehouse` e modelo semântico ao Power BI. Não promover dado sem gate ou apagar histórico para corrigir reconciliação.

## Fontes

- Microsoft Learn: [Medallion Lakehouse architecture](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture)
