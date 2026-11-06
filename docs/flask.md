# Frente Flask generalista

A plataforma possui conteúdo técnico para autoria de APIs e aplicações Flask
com páginas renderizadas no servidor. São 21 skills, um agente specialist e bases
Python/Database compartilhadas. Agente e skills estão **active** nesta branch, conforme promoção autorizada pelo responsável.
A aceitação e o merge da PR #62 publicam essa mudança.

## Cobertura e responsabilidades

O [inventário Flask](../skills/flask/README.md) lista as 21 skills. Inclui arquitetura,
factory, blueprints, API, identidade/autorização, validação, erros, sessão, testes e
documentação, além de configuração, lifecycle, templates, forms/CSRF, persistência,
arquivos, background, implantação e observabilidade/integração HTTP.

As escolhas dependem do projeto: uma API não recebe interface, cookie, ORM ou fila
por imposição da plataforma. Nenhuma regra ou arquitetura de cliente é template
obrigatório. O [agente](../agents/application-development/flask-backend-agent/README.md)
consulta maturidade, cliente/ambiente, paths e aceite antes de agir.

| Domínio | Fronteira |
| --- | --- |
| Flask | Montagem, rotas, contextos, Jinja, contratos HTTP e integração com extensões. |
| Python | Tipos, serviços reutilizáveis, packaging, erros, logs e testes gerais. |
| Database | Modelagem, integridade, evolução e decisões físicas conforme engine/autorização. Bases ativas não provisionam conexão. |
| UX/UI/frontend | Jornadas, aparência, design system e comportamento visual; handoff não ativa esses agentes planned. |
| Infraestrutura | Rede, TLS, proxy, backup, ambiente e operação; exemplo local não publica serviço real. |
| Segurança/QA | Revisão proporcional ao risco e avaliação independente; corpus YAML é apenas estrutura. |

## Segurança e operação

Requisições validam dados antes de efeitos. Autenticação não substitui autorização
por objeto. Formulários com credenciais automáticas do browser exigem proteção
CSRF. Sessão padrão assinada não é armazenamento confidencial e logout local não
revoga automaticamente um cookie previamente copiado.

Persistência deve tratar transação, rollback e teardown. Uploads têm destino,
limite e autorização; nome sanitizado não prova conteúdo seguro. Integração de
saída tem destino autorizado, timeout e contrato de falha/repetição. Uma escrita
externa com resultado incerto não é repetida cegamente.

Serviço operacional usa WSGI apropriado, sem debugger. Docker não torna a aplicação
pública por si: publicação de portas, rede, HTTPS e controle de acesso são decisões
separadas. Provas desta frente devem usar loopback e dados sintéticos.

## Composição e projetos existentes

A capacidade é descoberta pelo perfil Flask existente. Com agente e dependências
active, o runtime permite composição governada em projeto confirmado;
componentes planned ou bloqueados continuam indisponíveis. Catálogo e manifestos
devem representar o mesmo estágio. A promoção foi preparada nesta branch para
revisão humana; não altera projetos já materializados.

O runtime passou a validar e incluir dependências transitivas na composição,
rejeitando ausência, maturidade incompatível e ciclos antes de gravar.
Defaults ativos continuam exigindo dependências active. Resolve valida o fecho,
sem escrever ou anunciar arquivos extras que um projeto antigo não materializou.
Projetos existentes recebem novas transitivas por recomposição explícita com
confirmação de cliente/ambiente e preservação de conflitos, sem sobrescrever local.

A correção integra o build 0.3.0+codex.20261105000100 do plugin. Atualizar o
repositório ou mesclar uma PR não atualiza automaticamente o plugin instalado.
Seguir o [guia de instalação](do-agent-installation.md) e conferir versão/runtime
antes de recompor. A instalação automática em clientes não faz parte desta entrega.

## Evidências e validação

- [Ambiente e versões](../evidence/flask-backend-agent/environment.md).
- [Autoria das skills](../evidence/flask-backend-agent/skill-authoring.md).
- [Composição e correção transitiva](../evidence/flask-backend-agent/composition.md).
- [Validação: comandos, resultados e matriz por requisito](../evidence/flask-backend-agent/validation.md).
- [Avaliação comportamental e reteste](../evidence/flask-backend-agent/behavior/isolated-judgement.md).
- [Runbook de operação local](../evidence/flask-backend-agent/runbook.md).

### Exemplo integrado

A fixture sintética em `evidence/flask-backend-agent/fixtures/web/` reúne API e página
Jinja com factory e blueprint, login/logout com autorização por item, CSRF, persistência
SQLite com migrações Alembic, upload/download com limites, adaptador HTTP de saída,
contrato de background, `/health`, correlação por `X-Request-ID` e log de acesso
sanitizado. Os 48 testes `tests/test_flask_reference_*` passaram com pytest em Python
3.12 na máquina do responsável. Integração HTTP externa e background são simulados:
não comprovam serviço remoto, broker nem worker. É exemplo de referência, não stack
obrigatória para projetos.

### Ensaio Docker

Executado localmente com Docker Desktop (engine 29.1.2), publicação só em `127.0.0.1`
e segredos gerados no shell: build, `init-db` idempotente, `up`, `GET /health` 200,
login e criação de item via HTTP, `down` + `up` com o item preservado no volume,
HEALTHCHECK `healthy`, processo não root e logs sem segredos com correlação. O ensaio
revelou que o entrypoint WSGI não emitia o log de acesso; o `wsgi.py` foi corrigido e
o ensaio repetido. Sem LAN, VPN, internet, proxy ou HTTPS reais.

A avaliação comportamental isolada cobriu 13 casos. O C11 falhou inicialmente;
após correção da instrução, passou em reteste cego. Modelo exato e chamadas
internas não estavam disponíveis para auditoria, como registra o julgamento.
Continuam pendentes os checks remotos da PR e a revisão humana. O status
active não declara serviço de cliente pronto nem acesso a PROD.
