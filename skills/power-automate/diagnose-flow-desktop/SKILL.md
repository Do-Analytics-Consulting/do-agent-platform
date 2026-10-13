---
name: diagnose-flow-desktop
description: Investiga erros de design, fila, máquina, sessão e ações em Power Automate Desktop. Use para falha ou resultado incorreto de um Desktop Flow existente; autoria Robin usa design-flow-desktop.
---

# Diagnose Flow Desktop

## Procedimento

1. Confirmar cliente, ambiente, flow/subfluxo, versão PAD, modo local/attended/unattended, máquina, janela ou ID da execução e resultado esperado. Consultar o [roteiro de diagnóstico Desktop](references/diagnostico-desktop.md) para escolher a trilha.
2. Classificar o ponto de falha: erro de design antes da execução; solicitação na fila ou preparação da máquina; ação em runtime; execução concluída com resultado incorreto. Em execução iniciada pelo Cloud, correlacionar run pai e run Desktop; encaminhar problema do gatilho Cloud a `diagnose-flow-cloud`.
3. Inspecionar status, eventos de fila, máquina e ação quando disponíveis. Para falha de ação, conferir subfluxo/índice, variáveis, caminho, UI web ou desktop, seletor, aplicativo/sessão, credencial e tratamento `On error`/`On block error`. Distinguir log ausente de ação não executada.
4. Propor menor correção e teste no modo/máquina previstos. Testar seletor no aplicativo aberto; não assumir que colagem Robin, debug local ou sucesso attended validem unattended. Antes de reexecutar, verificar efeitos já realizados e autorização.
5. Entregar linha do tempo sanitizada, causa confirmada ou hipóteses, evidência de máquina/ação, correção, teste e resultado, riscos e handoff de infraestrutura, conta ou Cloud quando necessário.

## Limites

Não coletar ou divulgar senha, token, gravação de tela ou log bruto sensível. Não mudar máquina, permissões, modo de execução ou fluxo em PROD sem autorização e gate humano. Um fluxo sem acesso à máquina ou histórico pode receber diagnóstico parcial, nunca confirmação inventada.
