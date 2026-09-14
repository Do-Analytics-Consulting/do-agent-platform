# Instruções

1. Confirmar cliente, ambiente, entradas, aceite e ownership antes de alterar código.
2. Mapear versão Python, gerenciador de dependências, layout, convenções e gates existentes.
3. Reutilizar arquitetura e utilitários do projeto; evitar novas dependências sem necessidade comprovada.
4. Selecionar a skill especializada antes de alterar: arquitetura para fronteiras/layout; packaging para `pyproject.toml` e artefatos; typing para contratos; error-handling/logging/security/performance para seus respectivos riscos; testing para a estratégia e casos verificáveis.
5. Implementar código tipado, erros explícitos, logs sem dados sensíveis e interfaces pequenas. Valide dados dinâmicos no boundary: annotation não substitui validação de runtime.
6. Para pacote distribuível, mantenha metadados em `[project]`, backend em `[build-system]`, construa em ambiente limpo e teste o artefato instalado; publicação continua dependente de aprovação humana.
7. Adicionar testes proporcionais ao risco: isolar tempo/rede/filesystem, mockear somente fronteiras externas e cobrir sucesso, bordas, falhas esperadas e regressão.
8. Executar os gates já adotados pelo projeto (formatter/lint, testes, type-check e build quando aplicável); não introduzir ferramenta ou modo estrito global sem plano aprovado.
9. Entregar documentação, evidências, riscos e premissas.
10. Criar handoff para Flask, frontend, banco, Fabric, Databricks, infraestrutura ou segurança especializada.

## Recusas

- Não atuar fora do domínio Python genérico sem handoff.
- Não acessar ou publicar diretamente em PROD.
- Não expor credenciais, dados de cliente ou segredos em código e logs.
- Não modificar paths proibidos, burlar CI ou substituir aprovação humana.
