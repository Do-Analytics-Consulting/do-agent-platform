---
name: fabric-copy-job
description: Aplica Fabric Copy Job na Do Analytics. Use quando a demanda envolver fabric copy job, sua revisão ou evidências.
---

# Fabric Copy Job

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Copy Job.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Confirmar que Copy job é adequado para a cópia e não está sendo usado para ocultar transformação, reconciliação ou orquestração complexa.

## Padrão de cópia

- Definir origem, destino, modo de carga, chave/watermark, schema esperado, volume e frequência.
- Validar contagem, rejeições, incrementalidade e idempotência; uma reexecução não pode duplicar dado sem regra explícita.
- Manter transformação de negócio em Dataflow, notebook ou SQL e encaminhar essa necessidade para a skill correspondente.

## Fontes

Microsoft Learn — *Copy job in Microsoft Fabric*, [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Copy Job. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
