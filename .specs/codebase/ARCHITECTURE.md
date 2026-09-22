# Architecture

**Padrão:** plataforma declarativa com runtime de bootstrap local.

## Fluxo principal

```text
catálogo + manifests + policies
          ↓
plugin Do Agent → snapshot GitHub pinado → runtime Python
          ↓
discovery / init / compose / validate / resolve
          ↓
.ai do projeto cliente + agentes e skills materializados
```

## Componentes

- `catalog.yaml`, `agents/`, `skills/` e `mcp/`: inventário e contratos.
- `adapters/project-discovery.yaml`: regras de descoberta orientadas por dados.
- `plugins/do-agent/runtime/`: snapshot, validação, composição e resolução.
- `policies/` e `contracts/`: limites bloqueantes e schemas.
- `scripts/`: validação estrutural, ownership, avaliações, links e segredos.

## Fronteiras

- O runtime grava apenas configuração governada no projeto cliente.
- Credenciais, OAuth, conectividade remota e escrita em PROD ficam fora do
  runtime.
- Kits MCP são invocados somente após aprovação explícita e a configuração
  efetiva determina o estado de prontidão.

