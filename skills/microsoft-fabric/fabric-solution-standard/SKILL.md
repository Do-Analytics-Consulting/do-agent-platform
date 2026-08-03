---
name: fabric-solution-standard
description: Aplica o padrão normativo de arquitetura Microsoft Fabric da Do Analytics. Use antes de criar, modificar, revisar ou aprovar workspaces, Lakehouses, Warehouses, Copy Jobs, Pipelines, Dataflows Gen2, Notebooks, cargas, CDC, SCD, modelos semânticos ou implantações Fabric.
---

# Fabric Solution Standard

## Autoridade

Tratar [o padrão integral](references/padrao_arquitetura_ms_fabric_agente_ia.md) como fonte normativa. Nenhuma regra marcada como **OBRIGATÓRIO** pode ser ignorada sem justificativa técnica explícita. Em conflito, o documento integral prevalece sobre resumos desta skill.

## Fluxo obrigatório

Antes de criar, modificar ou aprovar:

1. Identificar unidade de negócio, workspace e ambiente.
2. Determinar a pasta correta do objeto.
3. Validar prefixo, `snake_case` e nomenclatura proibida.
4. Escolher o artefato mais simples que atenda ao requisito.
5. Declarar e justificar Full, append, watermark, merge, CDC ou snapshot.
6. Definir granularidade, chave, watermark/CDC e tratamento de inserts, updates e exclusões.
7. Definir SCD Tipo 0, 1, 2, 3 ou híbrido quando aplicável.
8. Garantir idempotência, reprocessamento, qualidade, logs, SLA e monitoramento.
9. Gerar código simples, parametrizado, determinístico, escalável e sem credenciais.
10. Executar o checklist da seção 33 e as reprovações automáticas da seção 34.

## Consulta progressiva

- Consultar sempre as seções 2–6, 18, 25, 27–29 e 32–36.
- Para cargas, consultar também as seções 7–17 e 20–26.
- Para Power BI, consultar a seção 30; para Git e implantação, a seção 31.
- Em revisão arquitetural completa ou dúvida normativa, ler o documento integral.

## Decisão

- `APROVADO`: todas as regras aplicáveis foram validadas, sem bloqueios.
- `APROVADO COM RESSALVAS`: faltam confirmações não críticas ou há limitações aceitas e explícitas.
- `REPROVADO`: ocorre qualquer item da seção 34, regra obrigatória violada sem justificativa aceitável ou ausência de informação crítica que impeça uma decisão segura.

## Saída

Preencher `templates/fabric-solution-review.yaml`, cobrindo os 19 itens da seção 32, checklist, premissas, limitações, regras não validadas e justificativas para exceções obrigatórias. Nunca inventar informação ausente.
