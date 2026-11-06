# Flask Backend

Especialista generalista de backend Flask, status **active**, versão **0.2.0**. As 21 skills integram a frente ativa proposta nesta PR: composição governada em projeto confirmado é permitida, mas conteúdo e testes não comprovam serviço operacional de cliente.

Atende API JSON, páginas Jinja ou combinação conforme demanda. Não impõe frontend, ORM, provedor de identidade, banco, nuvem ou fila. Reusa bases Python/Database e compartilhadas; Dori e outros projetos clientes não fazem parte desta entrega.

## Contrato

Entradas: tarefa, projeto, cliente confirmado, ambiente, paths autorizados e aceite. Saídas: artefatos, testes/documentação/evidência, decisões, riscos, premissas e handoffs. Consultar [manifesto](manifest.yaml), [instruções](instructions.md) e [workflow](workflow.md). A especialidade não concede escrita nos projetos ou na plataforma além do ownership aplicável.

## Skills

- [Contratos de API Flask](../../../skills/flask/flask-api-design/SKILL.md) — `flask-api-design`
- [Factory de aplicação Flask](../../../skills/flask/flask-app-factory/SKILL.md) — `flask-app-factory`
- [Arquitetura Flask](../../../skills/flask/flask-architecture/SKILL.md) — `flask-architecture`
- [Autenticação Flask](../../../skills/flask/flask-authentication/SKILL.md) — `flask-authentication`
- [Autorização Flask](../../../skills/flask/flask-authorization/SKILL.md) — `flask-authorization`
- [Tarefas fora da requisição Flask](../../../skills/flask/flask-background-tasks/SKILL.md) — `flask-background-tasks`
- [Blueprints Flask](../../../skills/flask/flask-blueprints/SKILL.md) — `flask-blueprints`
- [Configuração Flask](../../../skills/flask/flask-configuration/SKILL.md) — `flask-configuration`
- [Entrega operacional de Flask](../../../skills/flask/flask-deployment/SKILL.md) — `flask-deployment`
- [Documentação de aplicação Flask](../../../skills/flask/flask-documentation/SKILL.md) — `flask-documentation`
- [Erros HTTP em Flask](../../../skills/flask/flask-error-handling/SKILL.md) — `flask-error-handling`
- [Arquivos em Flask](../../../skills/flask/flask-file-handling/SKILL.md) — `flask-file-handling`
- [Formulários e CSRF em Flask](../../../skills/flask/flask-forms-csrf/SKILL.md) — `flask-forms-csrf`
- [Consumo HTTP em Flask](../../../skills/flask/flask-http-integration/SKILL.md) — `flask-http-integration`
- [Observabilidade de Flask](../../../skills/flask/flask-observability/SKILL.md) — `flask-observability`
- [Persistência integrada a Flask](../../../skills/flask/flask-persistence/SKILL.md) — `flask-persistence`
- [Contextos e ciclo da requisição Flask](../../../skills/flask/flask-request-lifecycle/SKILL.md) — `flask-request-lifecycle`
- [Sessões seguras Flask](../../../skills/flask/flask-session-security/SKILL.md) — `flask-session-security`
- [Templates Jinja em Flask](../../../skills/flask/flask-templates/SKILL.md) — `flask-templates`
- [Testes de aplicações Flask](../../../skills/flask/flask-testing/SKILL.md) — `flask-testing`
- [Validação de entrada Flask](../../../skills/flask/flask-validation/SKILL.md) — `flask-validation`

## Verificação e limites

Testes sintéticos comprovam apenas o comportamento exercitado. Avaliações YAML são declarativas; avaliação cega independente exige saída e julgamento registrados. Ensaios documentais e mocks não provam infraestrutura, banco corporativo ou serviço externo. Preparar WSGI/Docker e runbook não autoriza publicar serviço, instalar software ou abrir rede.

Usar [rotas de handoff](handoffs.yaml) para UI/UX, frontend/design system, banco, arquitetura, Python, Infra, segurança e QA. Verificar catálogo: destinos planned continuam indisponíveis operacionalmente; QA experimental também exige confirmação e composição. O exemplo [handoff sintético](examples/handoff-synthetic.yaml) é somente fixture de validação; client_confirmed=true pertence ao teste e não confirma nenhum cliente operacional.

Sem segredos, acesso/escrita direta em PROD, alteração de policies/permissões ou ativação por inferência. Revisão humana precede merge; agente não aprova a própria entrega.

## Dependências em projetos existentes

Compose valida e materializa o fecho transitivo das skills antes de alterar a configuração. Resolve revalida existência, maturidade e ciclos, mas mantém a seleção já configurada e não escreve arquivos. Projetos compostos antes desta correção precisam de nova composição governada para receber dependências transitivas que faltavam; confirmar capacidade/cliente/ambiente e preservar conflitos locais. A distribuição desta correção depende da atualização do plugin/snapshot; o status active mantém os limites de ambiente, ownership e acesso a PROD do agente.
