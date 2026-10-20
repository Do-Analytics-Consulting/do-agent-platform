# Instalação e onboarding do Do Agent

Este guia padroniza a instalação do plugin `do-agent` em uma máquina Windows e a adoção de projetos pela `do-agent-platform`.

Depois da instalação, siga o [guia de trabalho com agentes](do-agent-usage-guide.md) para abrir demandas, usar `do-spec-driven`, revisar mudanças e retomar sessões.

## Pré-requisitos

- Codex instalado e autenticado com a conta de trabalho;
- Git disponível na máquina;
- conta GitHub corporativa membro da organização `Do-Analytics-Consulting`;
- ao menos permissão de leitura no repositório privado `do-agent-platform`;
- SSO da organização autorizado, quando exigido;
- transporte Git local autenticado com a mesma conta;
- plugin GitHub do Codex instalado e conectado para operações de repositório, issues e PRs.
- em Windows, Machine Readiness verifica Python, `uv`, Git, Node.js 18+ e `npx` antes de `setup` ou de instalar MCPs. A verificação não escreve arquivos, instala software ou acessa rede.
- em uma máquina nova, o agente deve pedir autorização explícita para executar uma vez `runtime/do-agent.ps1 setup`, que prepara o cache local de `PyYAML` e `jsonschema`. O runtime opera offline e não tenta acessar PyPI ao iniciar um projeto.

A conexão do plugin GitHub e a autenticação do Git local são independentes. O plugin GitHub não fornece automaticamente credenciais ao comando usado para instalar o marketplace privado.

## Instalação padrão

Depois que o runtime estiver integrado à `main`, abra uma tarefa no Codex e envie:

> Configure o Do Agent nesta máquina usando o repositório privado <https://github.com/Do-Analytics-Consulting/do-agent-platform>. Verifique primeiro se o Git local consegue acessar o repositório. Instale o marketplace a partir da `main` e depois instale o plugin `do-agent@do-analytics`. Se o `uv` não estiver disponível, peça minha autorização para instalá-lo. Não clone a plataforma dentro de um projeto de cliente. Ao terminar, confirme a versão instalada e informe que preciso abrir uma nova tarefa no Codex.

Os comandos correspondentes são:

```powershell
codex plugin marketplace add Do-Analytics-Consulting/do-agent-platform --ref main
codex plugin add do-agent@do-analytics
```

Para testar uma versão ainda não integrada, substitua `main` pelo nome exato da branch publicada:

```powershell
codex plugin marketplace add Do-Analytics-Consulting/do-agent-platform --ref <branch-publicada>
codex plugin add do-agent@do-analytics
```

Após a instalação, abra uma nova tarefa no Codex para carregar as skills do plugin.

## Preparação da máquina

Antes de preparar o runtime ou instalar um MCP, o agente executa `runtime/do-agent.ps1 readiness check`. Caso encontre uma pendência, ele mostra o plano antes de alterar a máquina: dependência, identificador interno, pacote `winget` permitido, motivo e MCPs afetados.

Cada runtime-base exige aprovação explícita e granular. Uma aprovação para `nodejs` não aprova `python`, `uv` ou `git`. Depois de uma instalação aprovada, o agente roda o check novamente e só retoma `setup` ou o kit MCP quando os requisitos estiverem `ready`.

O primeiro escopo é Windows + `winget`. Se `winget` não estiver disponível, o agente orienta a instalação manual e não usa downloads por URL, `curl`, scripts remotos ou instalações silenciosas. Machine Readiness não instala Power BI Desktop, extensões de IDE ou Databricks CLI; não executa login/OAuth, não configura perfis, não grava segredos e não altera PATH manualmente. Autenticação de Databricks, Fabric e outros serviços continua uma etapa manual separada.

## Projeto novo

Crie ou abra uma pasta vazia no Codex e envie primeiro:

> Preciso iniciar um projeto com o Do Agent. Ele será para `<objetivo, tecnologias, fontes de dados e entregáveis>`. Mostre as capabilities disponíveis, bloqueadas e as lacunas da plataforma antes de criar arquivos.

O planejamento é somente leitura. Depois de revisar o resultado, envie:

> Inicialize esta pasta como um projeto governado pelo Do Agent. O cliente é `<client_id>`, nome `<nome do cliente>`, owner `<responsável>`, ambiente `<local|dev|hml|prod>`. Confirmo que o cliente é `<client_id>` e o objetivo é `<objetivo já planejado>`.

Passe o objetivo confirmado como `--intent` ao comando `init`; assim o bootstrap o registra em `.ai/project-intent.yaml`. O comando cria `.ai/`, cria `AGENTS.md` somente se ele ainda não existir e materializa as capabilities já `active` no template em `.agents/skills` e `.codex/agents`. Isso inclui as bases de eficiência, marca e spec-driven. Capabilities apenas `planned`, `blocked` ou ausentes na plataforma são explicadas, mas não ativadas.

## Projeto existente

Abra o repositório existente no Codex e envie:

> Adote este repositório no Do Agent. O cliente é `<client_id>`, nome `<nome do cliente>`, owner `<responsável>`, ambiente `<local|dev|hml|prod>`. Confirmo que o cliente é `<client_id>`. Preserve todos os arquivos existentes.

Antes de ativar qualquer capability, o Do Agent inspeciona o projeto em modo somente leitura, apresenta os domínios detectados, as evidências e a maturidade atual de cada conjunto e solicita confirmação explícita. A descoberta é genérica e dirigida pelos perfis da plataforma, não por uma tecnologia fixa. Depois da confirmação, materializa somente as skills em `.agents/skills` e os agentes em `.codex/agents` necessários para o projeto. Itens ainda `planned` podem ser propostos, mas não são ativados. Abra uma nova tarefa após essa composição.

O runtime recusa sobrescrever uma pasta `.ai/` existente ou skills/agentes locais conflitantes. Se `AGENTS.md` já existir, ele é preservado.

## Verificação e solução de acesso

Se a instalação não conseguir ler o repositório, peça ao Codex para verificar o acesso do Git local com:

```powershell
git ls-remote https://github.com/Do-Analytics-Consulting/do-agent-platform.git HEAD
```

Se houver falha, autentique o Git da máquina com a conta corporativa, confirme a permissão no repositório e autorize o SSO. Não copie tokens ou credenciais para prompts, arquivos do projeto ou commits.

Ao concluir a instalação ou o bootstrap, registre:

- versão instalada do plugin;
- referência e commit da plataforma;
- cliente e ambiente confirmados;
- arquivos criados e preservados;
- resultado da validação do projeto.
