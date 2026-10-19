---
name: do-observability
description: Define sinais, alertas e resposta para operações da Do Analytics sem expor dados sensíveis. Use em instrumentação, dashboards e incidentes.
---

# Do Observability

## Procedimento

1. Identifique operação crítica, usuário afetado, sinal de sucesso, falha e tempo máximo aceitável para perceber o problema.
2. Escolha eventos, métricas e traces que permitam responder o que falhou, onde e desde quando. Use identificadores de correlação sem dados pessoais ou segredos.
3. Defina alerta apenas para condição acionável, com dono, limiar, janela e ação de resposta. Evite alerta por volume sem impacto.
4. Valide em DEV um evento de sucesso e uma falha controlada; confira que dashboard e alerta apontam para a mesma operação e ambiente.
5. Registre retenção, custo e acesso dos sinais. Não envie payloads sensíveis nem misture telemetria de clientes.

## Saída

Entregue mapa sinal → condição → ação, teste do alerta, lacunas e handoff ao operador do serviço. Um dashboard existente não prova detecção de incidentes.
