---
name: fabric-pipelines
description: Aplica Fabric Pipelines na Do Analytics. Use quando a demanda envolver fabric pipelines, sua revisão ou evidências.
---

# Fabric Pipelines

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Pipelines.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Definir dependências, parâmetros, retry, timeout, idempotência e destino de cada atividade antes de agendar.

## Orquestração segura

- Pipeline coordena dependências; a lógica de transformação deve permanecer no item mais apropriado, como Dataflow Gen2, notebook ou SQL.
- Propagar ambiente e parâmetros de forma explícita; nunca codificar conexão, ID de workspace, segredo ou caminho de PROD no fluxo de DEV.
- Tratar falha por classe: transitória pode ter retry limitado; qualidade, permissão ou schema incompatível deve bloquear e gerar evidência, não retry infinito.
- Registrar execução, volume lido/escrito, watermark, origem, destino e erro acionável para reprocessamento.

## Fontes

Microsoft Learn — *Data Factory in Microsoft Fabric*, *Pipeline activities and parameters*.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Pipelines. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
