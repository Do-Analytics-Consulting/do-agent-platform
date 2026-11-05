# Skills Flask

21 skills generalistas, todas **experimental** nesta candidata. As 11 existentes foram aprofundadas em v0.2.0 e dez integrações foram acrescentadas em v0.1.0. Conteúdo e testes locais não promovem a capacidade a active automaticamente.

| Skill | Responsabilidade | Versão |
| --- | --- | --- |
| [flask-api-design](flask-api-design/SKILL.md) | Definir endpoints HTTP/JSON Flask, métodos, status, erros e paginação com contratos verificáveis. | 0.2.0 |
| [flask-app-factory](flask-app-factory/SKILL.md) | Montar instâncias Flask com configuração injetável, extensões init_app e registro determinístico de rotas. | 0.2.0 |
| [flask-architecture](flask-architecture/SKILL.md) | Escolher API JSON, páginas Jinja ou combinação e distribuir responsabilidades HTTP, domínio e integrações em projetos Flask. | 0.2.0 |
| [flask-authentication](flask-authentication/SKILL.md) | Integrar identidade, login e logout em Flask com mecanismo escolhido pelo projeto. | 0.2.0 |
| [flask-authorization](flask-authorization/SKILL.md) | Aplicar permissão por ação e recurso em views Flask antes de ler ou escrever dados protegidos. | 0.2.0 |
| [flask-background-tasks](flask-background-tasks/SKILL.md) | Definir execução de tarefas longas, dados explícitos e repetição segura fora do request Flask. | 0.1.0 |
| [flask-blueprints](flask-blueprints/SKILL.md) | Organizar rotas, endpoints, templates e recursos estáticos com Blueprint e registro na factory. | 0.2.0 |
| [flask-configuration](flask-configuration/SKILL.md) | Carregar e validar configuração Flask antes de iniciar extensões, distinguindo defaults, ambiente e overrides de teste. | 0.1.0 |
| [flask-deployment](flask-deployment/SKILL.md) | Preparar WSGI, Docker, configuração externa, persistência e runbook Flask para operação autorizada. | 0.1.0 |
| [flask-documentation](flask-documentation/SKILL.md) | Documentar contrato HTTP, configuração, testes e runbook reproduzível de uma app Flask. | 0.2.0 |
| [flask-error-handling](flask-error-handling/SKILL.md) | Traduzir erros Flask em respostas HTTP estáveis e registrar falhas sem expor internos. | 0.2.0 |
| [flask-file-handling](flask-file-handling/SKILL.md) | Receber e servir arquivos Flask com limites, destino controlado e autorização. | 0.1.0 |
| [flask-forms-csrf](flask-forms-csrf/SKILL.md) | Integrar validação de formulário e proteção CSRF Flask-WTF em fluxos com credenciais automáticas. | 0.1.0 |
| [flask-http-integration](flask-http-integration/SKILL.md) | Consumir APIs externas a partir de Flask com timeout, validação de resposta e destino autorizado. | 0.1.0 |
| [flask-observability](flask-observability/SKILL.md) | Integrar logs Python, correlação e endpoints de saúde em Flask sem expor segredos. | 0.1.0 |
| [flask-persistence](flask-persistence/SKILL.md) | Integrar conexão/sessão por contexto, transações, rollback e migração na aplicação Flask. | 0.1.0 |
| [flask-request-lifecycle](flask-request-lifecycle/SKILL.md) | Gerir request, g, current_app, hooks, teardown e comandos CLI Flask. | 0.1.0 |
| [flask-session-security](flask-session-security/SKILL.md) | Definir cookies, segredo externo, duração e logout da sessão Flask. | 0.2.0 |
| [flask-templates](flask-templates/SKILL.md) | Renderizar páginas Jinja com herança, escape, URLs e recursos estáticos Flask. | 0.1.0 |
| [flask-testing](flask-testing/SKILL.md) | Construir fixtures app/client/CLI e testes de comportamento Flask com recursos isolados. | 0.2.0 |
| [flask-validation](flask-validation/SKILL.md) | Validar parâmetros, JSON, limites e regras de domínio na fronteira Flask antes de efeitos. | 0.2.0 |

O [agente Flask](../../agents/application-development/flask-backend-agent/README.md) seleciona as skills segundo a demanda; API não exige templates/cookies, e a presença de skills de persistência, fila ou deployment não impõe biblioteca, provedor ou serviço. Cada skill contém entrada, procedimento, exemplo/ensaio verificável, falhas, saída, limites e fontes oficiais.

O [catálogo](../../catalog.yaml) registra IDs, maturidade e dependências coerentes com os manifestos. Bases Python, segurança, testes, documentação, observabilidade e migration-safety são reusadas; handoffs de UI/UX, banco, arquitetura e Infra respeitam a disponibilidade real dos destinatários. MCP fica vinculado ao agente, nunca à skill.

Os cinco grupos de casos por skill são avaliações declarativas; não provam comportamento do agente. Asserts executáveis comprovam apenas o cenário exercitado, e ensaios documentais não substituem integração, operação Docker ou avaliação independente. Nenhum conteúdo inclui regra ou dado de cliente, incluindo Dori. Segredos e escrita em PROD permanecem proibidos.
