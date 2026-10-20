---
name: do-documentation
description: Atualiza documentação de uso e operação conforme comportamento realmente entregue. Use em mudanças de interface, comando, permissão, CI ou processo.
---

# Do Documentation

## Procedimento

1. Identifique leitor, tarefa e versão do produto. Leia código, testes e documentação existente antes de descrever o comportamento.
2. Atualize o ponto de entrada e a referência afetados; preserve uma fonte de verdade e links relativos válidos. Exemplos devem usar dados sintéticos e comandos executáveis no ambiente indicado.
3. Explique pré-requisitos, passos, resultado observável, limites e recuperação de falhas. Distinga funcionalidade publicada, planejada, configurada e validada em UAT.
4. Confira nomes de comandos, flags, paths e estados no código atual. Não transforme um check estrutural em alegação de execução ou resultado de negócio.
5. Rode verificação de links e exemplos quando possível; registre o que não pôde ser verificado.

## Saída

Entregue páginas alteradas, público afetado, fonte da afirmação e evidência de revisão. Faça handoff de conteúdo técnico que dependa de especialista; não invente garantia, acesso ou capacidade.

Exemplo: escreva “o CI Databricks confere um subconjunto estático do bundle” quando essa é a evidência; reserve “job executado” para uma execução registrada no workspace.
