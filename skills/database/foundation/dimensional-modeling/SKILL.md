---
name: dimensional-modeling
description: Define grão, fatos, dimensões e histórico para consumo analítico.
---

# Dimensional Modeling

## Decisão

Projetar cada processo de negócio para análise, definindo o grão da fato antes de escolher dimensões, medidas ou estratégia de histórico.

## Entradas

- processo de negócio, perguntas analíticas e métricas homologadas;
- eventos de origem, frequência de carga, atraso aceitável e retenção;
- regras de histórico e entidades conformadas.

## Procedimento

1. Declarar o grão de cada fato em uma frase e recusar métricas de grãos incompatíveis na mesma tabela.
2. Separar fatos, dimensões, atributos descritivos, medidas e dimensões degeneradas; documentar aditividade por medida.
3. Definir dimensões conformadas, membro desconhecido e tratamento de chegada tardia antes de carga.
4. Escolher SCD 1, 2 ou outro tratamento com base na pergunta analítica e na necessidade de auditoria; não usar surrogate key sem essa justificativa.
5. Produzir modelo lógico e critérios de carga; encaminhar implementação ao workload e tecnologia adequados.

## Evidências e aceite

- matriz processo–fato–dimensão e declaração de grão;
- catálogo de medidas com fórmula, aditividade e fonte;
- política de SCD, desconhecidos e dados tardios;
- cenários que provem que agregações não duplicam fatos.

## Riscos e limites

- não misturar grãos nem tratar dimensão lenta como fato sem decisão explícita;
- PK, índices, tipos temporais e particionamento pertencem às skills de workload e tecnologia;
- não executar carga, conectar fontes ou publicar em PROD.
