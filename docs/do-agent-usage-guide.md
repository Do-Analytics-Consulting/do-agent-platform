# Guia de trabalho com agentes na Do Agent Platform

Este guia é para quem desenvolve com o Codex em um projeto governado pela Do Agent Platform. Use o agente como colaborador para planejar, implementar e verificar uma mudança; o responsável continua decidindo requisitos, aprovando acessos e revisando a entrega. Para preparar a máquina e instalar o plugin, siga o [guia de instalação](do-agent-installation.md).

## 1. Prepare o projeto uma vez

Com os [pré-requisitos e acesso ao GitHub](do-agent-installation.md#pré-requisitos) preparados, instale o marketplace privado e o plugin:

```powershell
codex plugin marketplace add Do-Analytics-Consulting/do-agent-platform --ref main
codex plugin add do-agent@do-analytics
```

Siga o [procedimento de instalação](do-agent-installation.md#instalação-padrão) para preparo da máquina e solução de acesso. Depois, abra **uma nova tarefa no Codex**. Abra a pasta do projeto, não uma cópia da plataforma dentro dele.

Para um projeto novo, descreva primeiro o objetivo. Para um repositório existente, peça descoberta. Esses passos são somente leitura e mostram as capabilities propostas, sua maturidade e lacunas antes de criar arquivos:

> Quero iniciar um projeto para `<objetivo>`, usando `<tecnologias>`, com `<fontes de dados>` e entregando `<artefatos>`. Use o Do Agent para planejar as capabilities e mostrar lacunas antes de criar arquivos.

> Descubra as capabilities deste repositório com o Do Agent. Mostre os arquivos que sustentam cada proposta, o que está pronto ou bloqueado e o que seria criado. Ainda não componha nada.

Revise o plano com o agente. Confirme **cliente (`client_id`), nome, owner, ambiente** (`local`, `dev`, `hml` ou `prod`) e cada capability que deseja ativar. O owner é um identificador explícito e válido, exigido por `init` e `adopt`. Para continuar, peça `init` na pasta nova ou `adopt` no repositório existente; depois peça `compose` apenas das capabilities confirmadas e prontas. O bootstrap preserva arquivos existentes e conflitos bloqueiam a operação. Exemplo:

> Adote este repositório no Do Agent. Cliente `<client_id>`, nome `<nome>`, owner `do-analytics`, ambiente `dev`; confirmo o cliente `<client_id>` e as capabilities `<ids já apresentados>`. Preserve os arquivos atuais, mostre o resultado e não ative capabilities planejadas ou bloqueadas.

O projeto passa a ter governança em `.ai/`, skills selecionadas em `.agents/skills` e descrições de agentes em `.codex/agents`. Abra outra tarefa do Codex após a composição para carregá-las. Esses arquivos **não são processos ou subagentes em execução**: descrevem papéis e procedimentos disponíveis ao agente da conversa. A composição não instala automaticamente MCPs ou CI. [Detalhes do bootstrap](../plugins/do-agent/skills/do-agent-bootstrap/SKILL.md).

Ao citar um agente pelo ID na conversa, peça que o Codex use a definição materializada e confirme no `resolve` que a capability está ativa. A menção ao ID não inicia, por si só, um subagente separado; quando precisar de delegação real, peça essa ação explicitamente e confira o resultado.

### Documente o projeto após a composição

Peça o plano de documentação oficial pelo comando `documentation`, sem escrita. O [guia privado Do-Analytics](https://github.com/Do-Analytics-Consulting/Do-Analytics) é a fonte única de autoria; a plataforma distribui sete modelos Markdown da revisão `814b779dc934807786a3ba7f5fb1f614bcf682de`, com hashes verificáveis. Cada projeto/cliente usa seu próprio repositório. Escolha um destino relativo compatível com a documentação existente (padrão `docs`), inclusive a raiz documental de um artefato; não é obrigatório copiar a árvore do guia.

> Após a composição, planeje a documentação deste projeto em `<destino relativo>`, cliente confirmado `<client_id>`, ambiente `dev`. Mostre os arquivos propostos, preservados e pendências. Use a mesma revisão imutável da plataforma na aplicação e preserve todo documento existente. Depois da revisão do plano, aplique somente os modelos ausentes.

```powershell
& <plugin-root>\runtime\do-agent.ps1 documentation --project <projeto> --confirm-client <cliente> --environment dev --destination docs --platform-ref <commit-imutável-da-plataforma>
& <plugin-root>\runtime\do-agent.ps1 documentation --project <projeto> --confirm-client <cliente> --environment dev --destination docs --platform-ref <mesmo-commit-imutável-da-plataforma> --apply --expected-commit <snapshot_commit-do-plano>
```

Substitua os placeholders; revise o plano antes da aplicação. São três modelos comuns: arquitetura, fontes de dados e implantação. Com `power-bi` ou `power-bi-report` efetivamente ativa, entram também contexto de negócio, dicionário de dados, dicionário de medidas e avaliação. A detecção de tecnologia não basta. O comando não muda `init`/`adopt`/`compose`, não busca o guia separadamente e não exige nova autenticação.

Documentos existentes permanecem intactos; diferenças viram pendência de revisão manual por PR. `.ai/documentation.yaml` registra a origem apenas dos documentos realmente criados e preserva a proveniência original em reaplicações. Peça ao especialista que use `do-documentation`, leia documentos e evidências locais, preencha somente fatos verificados e marque desconhecidos como **A confirmar**. Modelo criado ainda precisa de preenchimento e revisão: não significa documentação concluída, aceite ou QA executado. Preserve ADRs, evidências, governança e modelos Word/PowerPoint; não copie relatórios reais nem execute scripts do guia. Consulte os [resultados, bloqueios e recuperação do comando](do-agent-runtime.md#documentação-oficial-de-projetos).

## 2. Comece cada demanda com contexto e preflight

Abra o repositório governado e informe um resultado observável, escopo e restrições. Peça que o agente leia `.ai/project.yaml`, `.ai/capabilities.yaml`, `.ai/permissions.yaml` e `AGENTS.md`, execute `validate` com cliente/ambiente confirmados e `resolve` para as capabilities da tarefa **antes de planejar a solução ou editar**. Depois, leia os manifestos dos agentes e das skills resolvidos e o ownership pertinente à mudança. O `resolve` informa quais agentes, skills e MCPs estão permitidos e o estado dos MCPs; uma sugestão de MCP não autoriza instalação ou login.

> No projeto `<pasta>`, precisamos `<comportamento desejado>`. Critério de aceite: `<resultado verificável>`. Cliente confirmado `<client_id>`, ambiente `dev`. Leia a governança do projeto; use o Do Agent para validar e resolver as capabilities da tarefa. Mostre os limites e então planeje a mudança.

Se uma capability necessária ainda não estiver ativa, peça descoberta e avalie a evidência antes de confirmar sua composição. Um agente de domínio próximo não substitui uma capability ausente. O [runtime](do-agent-runtime.md) explica o que cada comando faz.

## 3. Trabalhe com os papéis certos

O **coordenador** organiza a demanda, identifica domínios, dependências e riscos, e integra os resultados. Um **especialista** implementa apenas dentro do seu domínio e ownership. Um **revisor** aponta achados com evidências; não corrige silenciosamente o trabalho que está revisando. Peça handoff quando a mudança exigir outro domínio. Os papéis seguem [ownership](../policies/path-ownership.yaml) e as permissões do projeto, inclusive quando uma pessoa ou agente tiver acesso técnico mais amplo.

> Coordene esta demanda. Indique os especialistas permitidos pelo `resolve`, divida o trabalho por domínio e peça revisão independente do diff. Não deixe o revisor alterar arquivos; traga os achados para correção pelo responsável pela implementação.

Não é necessário acionar vários agentes para uma correção pequena. Em mudanças maiores, peça ao coordenador que atribua tarefas delimitadas e confira conflitos de arquivos antes de paralelizar. A [skill de planejamento](../skills/shared/do-spec-driven/SKILL.md) descreve quando delegar e quando trabalhar diretamente. Os agentes `qa-automation-agent` e `security-agent` ainda estão `planned`; peça revisão humana independente enquanto não forem ativados e resolvidos no projeto.

Exemplo de uma demanda Python, **se** o `resolve` retornar os agentes citados e as permissões cobrirem os arquivos:

> Adicione ao importador Python a rejeição de CSV sem a coluna `valor`. Aceite: CSV válido continua importando; CSV sem `valor` retorna erro claro, sem gravar dados. Após `validate` e `resolve`, peça ao `delivery-orchestrator-agent` para delimitar a mudança e ao `python-application-agent` para implementar no módulo do importador e testes correspondentes. Use dados sintéticos. Peça revisão humana independente dos casos e do diff; traga arquivos alterados, testes executados, riscos e handoff se surgir trabalho de outro domínio.

## 4. Use `do-spec-driven` para desenvolver

Peça a skill pelo nome (`do-spec-driven`) ou em linguagem natural. Não há comando especial de chat neste guia. A skill ajusta a profundidade ao tamanho da mudança: uma correção pequena pode usar modo rápido; uma feature maior pede especificação, desenho e tarefas antes da execução.

> Use a skill `do-spec-driven` para implementar `<feature>`. Primeiro confirme escopo, critérios de aceite e riscos; consulte o código existente. Execute em passos pequenos na branch da demanda, verifique cada etapa e registre decisões e pendências em `.specs/`.

> Corrija `<bug>` com `do-spec-driven` em modo rápido. Reproduza o problema, encontre a causa, faça a menor alteração e rode o teste pertinente.

Em um projeto existente, peça mapeamento do código quando o agente ainda não conhece a arquitetura. Leia os artefatos da feature em `.specs/features/<feature>/` e as decisões em `.specs/project/STATE.md` quando existirem; a skill cria só os documentos necessários. Consulte o [fluxo da skill](../skills/shared/do-spec-driven/README.md) e a [referência de handoff](../skills/shared/do-spec-driven/references/session-handoff.md).

## 5. Entregue mudança revisável

Peça uma branch própria, commits coerentes e PR. A implementação deve alcançar os testes, documentação e configuração afetados; a descrição da PR deve explicar o comportamento, as evidências de verificação, premissas e riscos. O revisor examina o diff e o código relacionado; o especialista corrige os achados e refaz as verificações pertinentes. O humano aprova a integração. Não faça escrita direta em PROD nem inclua segredos em prompts, arquivos ou commits.

> Implemente na branch desta demanda. Rode os testes e validações aplicáveis, atualize a documentação afetada e prepare uma PR com evidências, riscos e premissas. Peça revisão independente; trate cada achado antes de apresentar a entrega para aprovação.

Se o projeto recebeu um perfil de CI (`power-bi`, `fabric` ou `databricks`), a PR executa os checks correspondentes **somente depois de o perfil ter sido planejado, aprovado e aplicado no próprio repositório**. O [guia de CI](project-ci-validation.md) descreve comandos, cobertura e limites: os checks estáticos e o scanner de segredos não substituem testes de cálculo, dados, notebooks, jobs ou regras de negócio pelo analista.

## 6. Encerre e retome uma sessão

Antes de parar, peça ao agente para atualizar `.specs/HANDOFF.md` com o que foi concluído, tarefa atual, próximo passo, bloqueios, branch, arquivos não commitados e decisões relacionadas em `STATE.md`. Na próxima tarefa, peça leitura do handoff e do estado antes de continuar:

> Encerre esta sessão com `do-spec-driven`: atualize `.specs/HANDOFF.md` com estado real da branch, evidências, pendências e próximo passo. Registre decisões duráveis em `.specs/project/STATE.md`.

> Retome este projeto com `do-spec-driven`. Leia `.specs/HANDOFF.md`, `.specs/project/STATE.md` e o estado atual do Git; confirme o que ainda vale e continue pelo próximo passo registrado.

Neste repositório, `.specs/` está no `.gitignore`: é **memória local**, não viaja automaticamente na PR ou para outra máquina. Confira o `.gitignore` de cada projeto antes de presumir que o handoff foi compartilhado. Para compartilhar uma decisão ou instrução de continuidade com a equipe, registre-a também em documentação versionada ou na PR, conforme as permissões do projeto. O handoff não substitui testes, revisão ou a descrição da PR.

## Limites que sempre valem

Respeite a precedência: segurança, cliente, ambiente, tecnologia, padrões Do, skill e decisão livre. `never_access` proíbe leitura e escrita; `never_modify` proíbe edição mesmo quando há permissão geral. Credenciais e segredos ficam fora do Git e dos prompts. PROD não recebe escrita direta por agentes; alterações exigem o fluxo e a aprovação humana previstos para o projeto. Falha de preflight, capability bloqueada ou trabalho fora do ownership exige correção do contexto ou handoff, não contorno.
