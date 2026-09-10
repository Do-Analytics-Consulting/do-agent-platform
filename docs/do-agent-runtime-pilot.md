# Piloto do runtime Do Agent

O plugin `do-agent` é a porta de entrada do Codex para a governança versionada deste repositório. Ele é instalado uma vez em cada máquina; cada projeto mantém somente sua configuração `.ai/`.

O procedimento completo para preparar uma nova máquina e iniciar ou adotar projetos está em [Instalação e onboarding do Do Agent](do-agent-installation.md).

## Limites do primeiro corte

O piloto executa localmente e sempre busca a plataforma por uma URL HTTPS do GitHub. Ele inicializa ou adota projetos sem sobrescrever arquivos, reutiliza o preflight oficial da versão remota e resolve apenas capabilities ativas solicitadas pelo orquestrador.

Ainda não fazem parte deste corte: criação automática de subagentes, provisionamento de credenciais, escrita em produção, atualização silenciosa e instalação automática de ferramentas externas.

## Fluxo

1. Instalar o marketplace e o plugin a partir de uma referência do GitHub.
2. Abrir uma nova tarefa no Codex.
3. Criar uma pasta vazia ou abrir um repositório existente.
4. Solicitar a inicialização ou adoção com confirmação explícita do cliente e ambiente.
5. Em cada tarefa, validar o projeto e resolver as capabilities necessárias antes de editar.

Como o repositório é privado, o usuário deve entrar com sua conta GitHub corporativa, ser membro da organização `Do-Analytics-Consulting`, receber ao menos leitura em `do-agent-platform` e autorizar o SSO quando exigido. O transporte Git usado pelo marketplace deve estar autenticado com essa conta. O plugin GitHub do Codex atende às operações de API do agente, mas sua autenticação não é tratada como credencial implícita para essa instalação local. Se `uv` estiver ausente, o Codex pode instalá-lo após confirmação do usuário.

## Evidência mínima

Uma validação do piloto deve registrar:

- URL, referência e commit baixados do GitHub;
- arquivos criados e preservados pelo bootstrap;
- cliente e ambiente confirmados;
- capabilities, agentes, skills e MCPs resolvidos;
- resultado dos testes e das validações do repositório.
