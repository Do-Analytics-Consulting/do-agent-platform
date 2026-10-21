# Modelos oficiais de documentação de projetos

Este diretório distribui uma cópia fiel dos sete modelos Markdown da fonte
oficial [Do-Analytics-Consulting/Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics/tree/814b779dc934807786a3ba7f5fb1f614bcf682de).
O guia upstream permanece a fonte única de autoria; a plataforma mantém sua
governança, permissões e execução.

O [manifesto](manifest.yaml) fixa repositório, revisão imutável, caminhos e
SHA-256 dos arquivos em `files/`. `capabilities: []` identifica modelos comuns;
uma lista preenchida seleciona o modelo quando qualquer capability indicada
estiver efetivamente ativa. Os quatro modelos Power BI atendem `power-bi` ou
`power-bi-report`.

Não editar os modelos nesta cópia de distribuição. Sincronizar somente por PR
revisada que atualize o commit fixado, copie os bytes upstream sem alterações
e confira novamente os hashes dos sete arquivos. Não incluir scripts, exemplos
de projetos reais ou credenciais.

Os modelos mantêm placeholders para preenchimento posterior com evidências do
projeto. Sua presença não comprova documentação concluída, aceite ou QA.
