# Machine Readiness

**Status:** Done

## Objetivo

Preparar uma máquina Windows nova para executar o Do Agent e seus MCPs locais
sem depender de conhecimento prévio do usuário, mas sem instalar software,
autenticar serviços ou gravar credenciais sem aprovação explícita.

## Contexto

Hoje o launcher falha diretamente quando `uv`, Python, Node.js ou Git não
estão disponíveis. Os kits conseguem instalar seus próprios pacotes, mas não
os runtimes-base. Isso interrompe o bootstrap antes que o agente consiga
explicar a ausência e retomar o fluxo.

## Requisitos

- **MR-01 — Diagnóstico sem mutação.** Um preflight executável antes do
  runtime Python deve verificar no Windows: Python utilizável pelo Do Agent,
  `uv`, Git, Node.js 18+ e `npx`. A resolução do Python deve seguir o launcher:
  `DO_AGENT_PYTHON`, runtime empacotado pelo Codex e, por último, `PATH`.
- **MR-02 — Resultado estruturado.** O preflight deve retornar, em formato
  legível e estruturado, o estado `ready`, `missing`, `unsupported-version`
  ou `unverified` por dependência, a versão encontrada e o motivo de uso.
- **MR-03 — Dependências por MCP.** O registro MCP deve declarar as
  dependências de máquina de cada instalador local. No escopo inicial:
  `power-bi-local`, `power-bi-report-local` e `fabric-local` exigem Node 18+
  e `npx`; `databricks-local` exige Python, Git e `uv`.
- **MR-04 — Plano antes de instalar.** Quando houver pendências, o agente
  deve apresentar o plano exato (dependência, pacote `winget`, motivo e MCPs
  afetados) antes de qualquer instalação.
- **MR-05 — Aprovação granular.** A instalação exige a aprovação explícita
  do identificador da dependência. Não há instalação silenciosa nem uma
  aprovação genérica para software arbitrário.
- **MR-06 — Allowlist Windows.** A primeira versão usa apenas uma allowlist
  de pacotes `winget` versionada: `Python.Python.3.12`, `Astral.uv`,
  `Git.Git` e `OpenJS.NodeJS.LTS`. O estado de `winget` só integra o plano
  quando uma dependência instalável está pendente. Sem `winget` nesse caso,
  o resultado deve orientar o usuário, sem usar downloads ou scripts remotos
  alternativos.
- **MR-07 — Verificação e retomada.** Após uma instalação aprovada, o
  preflight deve revalidar a versão. O agente só pode retomar `setup` ou
  `install-mcp` se as dependências necessárias estiverem `ready`.
- **MR-08 — Limites de segurança.** Não instalar Power BI Desktop, extensões
  de IDE, CLIs de cliente, autenticar em serviços, alterar PATH manualmente,
  elevar privilégios, armazenar segredos ou executar login OAuth.
- **MR-09 — Estado efêmero.** O inventário da máquina não é gravado em `.ai/`
  nem enviado a repositórios. O projeto mantém somente seus recibos MCP já
  existentes.
- **MR-10 — Experiência guiada.** A skill Do Agent deve invocar o diagnóstico
  antes do `setup` e de instalações MCP, explicar a pendência em linguagem
  simples e pedir autorização somente quando houver ação necessária.

## Critérios de aceite

- Em máquina com todas as dependências, o diagnóstico não escreve arquivos,
  não acessa rede, informa `ready` e não bloqueia pela ausência de `winget`.
- Python 3.12+ empacotado pelo runtime do Codex é aceito mesmo quando o comando
  `python` não está no `PATH`.
- Sem Node.js, uma solicitação para instalar Fabric ou Power BI apresenta o
  pacote `OpenJS.NodeJS.LTS` e não executa `winget` sem aprovação.
- Com aprovação para Node.js, o instalador executa somente o pacote permitido,
  verifica Node 18+ e `npx`, e então permite o kit MCP continuar.
- Sem `winget`, uma dependência ausente permanece bloqueada com orientação
  clara; não há fallback por `curl`, instalador baixado ou npm global.
- Uma aprovação para `nodejs` não autoriza Python, Git ou `uv`.
- Autenticação Databricks/Fabric e uso de credenciais permanecem pendências
  independentes após o preflight.
- Testes cobrem presença, ausência, versão insuficiente, instalação negada,
  `winget` indisponível e revalidação após instalação simulada.

## Fora do escopo

- macOS, Linux e outros gerenciadores de pacote.
- Instalar Power BI Desktop, VS Code, extensões de IDE ou Databricks CLI.
- Logins, OAuth, perfis Databricks, tokens, certificados e segredos.
- Inventário persistente de software da máquina ou telemetria de host.
