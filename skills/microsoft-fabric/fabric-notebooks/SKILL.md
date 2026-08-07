---
name: fabric-notebooks
description: Aplica Fabric Notebooks na Do Analytics. Use quando a demanda envolver fabric notebooks, sua revisão ou evidências.
---

# Fabric Notebooks

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Notebooks.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Definir contrato de entrada/saída, parâmetros, dependências, custo e reexecução antes de executar.

## Padrão de notebook

- Usar notebook para transformação programática, processamento distribuído ou lógica que não cabe claramente em SQL/Dataflow; evitar notebook como substituto de pipeline ou documentação.
- Separar células de configuração, leitura, transformação, escrita e validação. Todo parâmetro deve ter finalidade e ambiente definidos.
- Escrever de modo idempotente, registrar watermark/versão e validar schema, contagem e qualidade antes de marcar a execução como concluída.
- Não incluir segredos, tokens ou dados sensíveis em células, outputs ou checkpoints versionados.

## Fontes

Microsoft Learn — *Microsoft Fabric notebooks*, [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Notebooks. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
