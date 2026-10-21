# Documentação

Decisões, entregas, testes, evidências, riscos e premissas permanecem neste projeto.

A referência de autoria da documentação é o [guia oficial privado Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics). Após compor as capabilities confirmadas, peça ao Do Agent o plano `documentation`, revise os arquivos e aplique explicitamente a mesma revisão. O padrão é `docs`; escolha outro destino relativo se o artefato já tem sua raiz de documentação, sem impor a árvore do guia.

O comando cria apenas modelos ausentes: arquitetura, fontes de dados e implantação; com `power-bi` ou `power-bi-report` ativa, também contexto de negócio, dicionários de dados e medidas e avaliação. Documentos existentes são preservados e diferenças exigem revisão manual por PR. `.ai/documentation.yaml` registra a origem somente dos documentos realmente criados.

Preencha placeholders somente com evidências verificadas; mantenha **A confirmar** para fatos desconhecidos. Preserve ADRs, governança, evidências e modelos Word/PowerPoint. Modelos criados não significam documentação concluída, aceite ou QA executado; não copie relatórios reais nem execute scripts do guia.
