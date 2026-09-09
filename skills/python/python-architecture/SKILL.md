---
name: python-architecture
description: "Define ou revise arquitetura Python: fronteiras de módulos, dependências, configuração, ciclo de vida e interfaces. Use ao iniciar, reestruturar ou avaliar um pacote Python antes de implementar detalhes de framework."
---

# Python Architecture

## Entrada

Confirme objetivo, contexto do cliente, ambiente autorizado, versão mínima de Python, interface pública, restrições de implantação e critérios de aceite.

## Procedimento

1. Inspecione o repositório antes de propor estrutura; preserve convenções e dependências já aprovadas.
2. Mapeie pontos de entrada, regras de negócio, adaptadores externos, persistência, configuração e fronteiras de confiança.
3. Separe regras de domínio de I/O, framework, CLI, banco e SDKs. Faça as dependências apontarem para interfaces estáveis, não para detalhes externos.
4. Defina layout de pacote, ownership e contratos públicos. Prefira `src/` quando o projeto for distribuível e houver risco de importar o checkout por engano.
5. Centralize composição, configuração e ciclo de vida no ponto de entrada. Não leia ambiente, crie clientes ou faça I/O ao importar módulos.
6. Declare invariantes, fluxos de erro e observabilidade nas fronteiras. Encaminhe padrões específicos de Flask, banco ou infraestrutura à skill especializada.
7. Entregue um diagrama ou mapa textual de dependências, decisões, alternativas rejeitadas e testes arquiteturais proporcionais ao risco.

## Critérios de qualidade

- Dependências entre camadas são unidirecionais e não há importações circulares.
- Configuração é validada uma vez e injetada onde for necessária; segredos não entram no código ou logs.
- Interfaces públicas, efeitos colaterais e compatibilidade são explícitos.
- Toda mudança estrutural tem migração, teste e evidência de validação.

## Saída

Entregue a estrutura proposta ou revisada, contratos públicos, decisões arquiteturais, testes, documentação, evidências, riscos, premissas e handoffs.

## Referência

Leia [architecture-patterns.md](references/architecture-patterns.md) ao definir camadas, configuração ou layout.

## Limites

Atue apenas na arquitetura Python. Não altere PROD, permissões, segredos ou dependências de produção sem aprovação humana. Aplique menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD; faça handoff do que estiver fora do escopo.
