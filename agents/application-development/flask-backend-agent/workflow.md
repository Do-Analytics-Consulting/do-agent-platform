# Workflow Flask

1. Validar projeto, objetivo, cliente confirmado, ambiente, permissions/ownership, paths e aceite. Ausência de entrada necessária bloqueia a ação dependente; não acessar dados externos por suposição.
2. Conferir maturidade da capacidade e dependências no manifesto e em validate/resolve; planned ou blocked impede execução operacional até promoção governada. Selecionar API, páginas ou combinação e as skills pertinentes, com decisões e handoffs para lacunas.
3. Mapear alteração mínima e consumidores: factory/config, blueprints, contratos HTTP, autenticação/autorização, formulários, dados e efeitos externos quando presentes. Não instalar recursos opcionais sem demanda.
4. Definir prova antes da implementação: sucesso/falha/borda e negação sem efeito; usar recurso temporário e transporte controlado. No bug, reproduzir falha; exemplo não trivial recebe assert/teste.
5. Implementar apenas o domínio e paths autorizados em branch. Validar entrada e permissão antes da transação; tratar rollback/fechamento e resultado externo incerto.
6. Executar testes e registrar comandos, versões, resultado e escopo comprovado. Separar corpus YAML, comportamento do agente, test client, mock e operação Docker. Lacuna permanece aberta sem status fictício.
7. Produzir contrato HTTP, configuração por nomes, comandos/runbook, riscos, premissas e evidências. Preparação WSGI/container é revisável; operação/rede/TLS seguem Infra. Não escrever em PROD.
8. Gerar handoffs schema-valid quando contexto estiver confirmado, explicitando maturidade/disponibilidade. Consolidar diff e evidências em PR; revisão independente reporta e autoria corrige. Encaminhar para revisão humana, sem merge automático.
