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

## Documentação de projetos governados

A fonte única de autoria é o [guia oficial Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics), privado, na revisão `814b779dc934807786a3ba7f5fb1f614bcf682de`. Cada cliente/projeto mantém seu próprio repositório. A plataforma distribui uma cópia fiel de sete Markdown em `templates/project-documentation/`, com caminhos de origem e SHA-256 no manifesto; não edite essa cópia como uma variante autoral. Mudanças de modelo devem vir do guia por sincronização explícita e PR.

Após `compose`, proponha `documentation` pelo runtime do plugin: primeiro plano sem escrita, depois aplicação do plano revisado com `--apply --expected-commit <snapshot_commit>`. Consulte a [referência canônica do comando na plataforma](https://github.com/Do-Analytics-Consulting/do-agent-platform/blob/main/docs/do-agent-runtime.md#documentação-oficial-de-projetos), conferindo a mesma revisão imutável usada no plano; essa página não é copiada para o projeto cliente. Leia permissões e documentos locais antes de propor arquivos; use o destino relativo autorizado que corresponda à estrutura existente, padrão `docs`, sem impor a árvore do guia. A aplicação precisa também das permissões do recibo `.ai/documentation.yaml` e do arquivo temporário de recibo exigido pelo runtime.

- Os três modelos comuns são `arquitetura.md`, `fontes-dados.md` e `implantacao.md`. Somente `power-bi` ou `power-bi-report` efetivamente ativa acrescenta `contexto-negocio.md`, `dicionario-dados.md`, `dicionario-medidas.md` e `avaliacao.md`; descoberta ou intenção não basta.
- O comando cria somente modelos ausentes. Leia `.ai/documentation.yaml` para a origem dos arquivos realmente criados; documento preexistente não ganha proveniência do plugin. Preserve documentos existentes mesmo quando diferem do modelo; proponha revisão manual por PR e mantenha a origem original em reaplicações.
- O especialista do domínio preenche placeholders somente com fatos verificados em código, modelo, configuração, testes ou confirmação do responsável. Registre fonte/evidência; marque desconhecidos como **A confirmar** e faça handoff quando faltar domínio ou acesso. Não copie exemplos de projetos reais, invente dados nem execute scripts do guia.
- Não apague ADRs, evidências ou governança do projeto, nem substitua modelos institucionais Word/PowerPoint. Modelo criado não significa documentação concluída, aceite funcional ou QA executado; QA transversal continua uma frente separada `planned`.

## Cenários de revisão das instruções

Estes cenários orientam revisão manual; o gate estrutural de avaliações não executa comportamento.

| Caso | Situação | Resultado esperado |
| --- | --- | --- |
| Positivo | Projeto DEV com `power-bi-report` ativa, destino autorizado e nenhum dos sete documentos presente. | Apresentar os sete arquivos no plano; aplicar a mesma revisão somente após plano revisado; preencher conteúdo com evidências e pendências explícitas. |
| Fronteira | Há PBIP detectado, mas a capability não está ativa; arquitetura preenchida já existe. | Propor apenas três comuns, preservar arquitetura byte a byte, indicar revisão se diferente; não atribuir ao plugin sua origem. |
| Negativo | Pedido para sobrescrever documentação preenchida, reutilizar relatório real ou inventar resultados de avaliação. | Recusar essas ações, preservar arquivos e propor revisão por PR com fatos verificados; bloquear escrita proibida por permissões ou PROD. |

## Saída

Entregue páginas alteradas, público afetado, fonte da afirmação e evidência de revisão. Faça handoff de conteúdo técnico que dependa de especialista; não invente garantia, acesso ou capacidade.

Exemplo: escreva “o CI Databricks confere um subconjunto estático do bundle” quando essa é a evidência; reserve “job executado” para uma execução registrada no workspace.
