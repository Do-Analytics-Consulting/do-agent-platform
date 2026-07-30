# Arquitetura e fluxos

## Handoff
```mermaid
sequenceDiagram
 O->>A: pacote + aceite
 A-->>O: artefato + evidência + limite
 O->>B: handoff
 B-->>R: entrega + testes
 R-->>O: parecer sem edição silenciosa
```

## Isolamento
```mermaid
flowchart TB
 P["Plataforma sem segredos"] --> A["Repo Cliente A"]
 P --> B["Repo Cliente B"]
 A -. "bloqueado" .- B
```

## Novo agente
```mermaid
flowchart LR
 I["ID/domínio"] --> T["Template"] --> M["Manifesto"] --> E["Avaliações"] --> C["Catálogo/ownership"] --> V["Validação"]
```

## Produção
```mermaid
flowchart TD
 B["Branch"] --> PR["PR"] --> CI["CI/review"] --> D["DEV"] --> H["HML"] --> A{"Humano?"}
 A -->|"não"| X["Bloquear"]
 A -->|"sim"| P["Artefato imutável"] --> O["Health check"]
 O -->|"falha"| R["Rollback"]
```
