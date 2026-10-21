# Templates

Templates seguros. Entradas e saídas seguem `contracts/`; segredos são proibidos.

- `do-analytics/`: modelos institucionais oficiais para documentos e apresentações.
- `client-project/`: estrutura isolada para projetos de clientes.
- [project-documentation/manifest.yaml](project-documentation/manifest.yaml): distribuição fiel de sete Markdown do [guia oficial privado Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics), fonte única de autoria, no commit `814b779dc934807786a3ba7f5fb1f614bcf682de`, com caminhos e SHA-256 por arquivo. Três modelos são comuns e quatro exigem `power-bi` ou `power-bi-report` ativa. Sincronização somente por PR; não editar variantes aqui, copiar relatórios reais ou executar scripts upstream.

Após `compose`, use o [plano e aplicação de documentação](../docs/do-agent-runtime.md#documentação-oficial-de-projetos). O destino relativo preserva a organização do projeto; arquivos existentes não são sobrescritos e o recibo `.ai/documentation.yaml` acompanha somente os realmente criados. O especialista preenche placeholders com evidências e **A confirmar** para lacunas. Estes modelos não substituem governança, ADRs, evidências ou modelos institucionais Word/PowerPoint; sua criação não comprova conclusão, aceite ou QA.
