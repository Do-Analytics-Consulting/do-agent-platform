---
name: fabric-dataflow-gen2
description: Criar, revisar, promover e diagnosticar Dataflows Gen2 do Microsoft Fabric com Power Query, conexões, parâmetros, destinos, folding, incrementalidade, refresh e CI/CD. Usar para ingestão e transformação tabular low-code reutilizável. Não usar para processamento Spark distribuído, streaming ou orquestração geral.
---

# Fabric Dataflow Gen2

## Fluxo obrigatório

1. Confirmar cliente, ambiente, fontes, destinos, conexões, volume, frequência, owner e aceite.
2. Inspecionar queries, dependências, parâmetros, destinations e histórico de refresh antes de editar.
3. Organizar staging, limpeza, regra e publicação; consultar [references/dataflow-patterns.md](references/dataflow-patterns.md).
4. Tipar cedo e tratar erro explicitamente. Validar folding e redução de dados contra a fonte real.
5. Definir schema drift, incrementalidade, chave, rejeições e comportamento de reexecução.
6. Externalizar conexão e parâmetros de ambiente; validar suporte de Git/deploy para a versão do item.
7. Executar refresh controlado, acompanhar estado terminal e reconciliar destinos.

## Regras

- Preferir passos nomeados, determinísticos e legíveis; evitar cadeia opaca de transformações automáticas.
- Não substituir erro por nulo sem regra e métrica de rejeição.
- Folding é hipótese a verificar, não garantia; transformação correta vem antes de otimização.
- Não duplicar query pesada quando referência/reuso atender com semântica clara.
- Não assumir que credencial, destination ou schedule foi promovido com a definição.

## Evidência mínima

Versão, fontes/destinos, parâmetros, status de folding quando aplicável, refresh ID, duração, contagens, rejeições, schema, configuração por ambiente e smoke test.

## Entrada

Objetivo, contexto do cliente, ambiente, fontes e destino autorizados, consultas existentes, regras de transformação, frequência, volume, classificação dos dados e critérios de aceite.

## Saída

Dataflow ou especificação versionável, testes de transformação e refresh, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Encaminhar transformação distribuída a `fabric-notebooks`, DAG a `fabric-pipelines`, cópia simples a `fabric-copy-job` e segurança a `fabric-security`.

## Fontes

- Microsoft Learn: [Dataflow Gen2 overview](https://learn.microsoft.com/en-us/fabric/data-factory/dataflows-gen2-overview)
- Microsoft Learn: [Fabric decision guide](https://learn.microsoft.com/en-us/fabric/fundamentals/decision-guide-pipeline-dataflow-spark)
