---
name: fabric-dataflow-gen2
description: Aplica Fabric Dataflow Gen2 na Do Analytics. Use quando a demanda envolver fabric dataflow gen2, sua revisão ou evidências.
---

# Fabric Dataflow Gen2

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Dataflow Gen2.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Validar schema, tipos, folding quando aplicável, destino e refresh antes de liberar o fluxo.

## Padrão Dataflow Gen2

- Usar para ingestão e transformações tabulares reutilizáveis; separar staging, limpeza e publicação em passos legíveis.
- Tipar dados logo após a origem e tratar erros de conversão explicitamente; não converter erro em nulo sem evidência e regra de negócio.
- Reduzir dados cedo e preservar folding até onde agrega valor; confirmar impacto com fonte e volume reais.
- Parâmetros e conexões são do ambiente, nunca valores fixos de PROD no artefato de DEV.

## Fontes

Microsoft Learn — *Dataflow Gen2 in Microsoft Fabric*, *Power Query best practices*.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Dataflow Gen2. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
