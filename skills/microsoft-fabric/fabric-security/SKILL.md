---
name: fabric-security
description: Projetar e revisar segurança Microsoft Fabric com menor privilégio, grupos Entra, papéis de workspace, permissões de item, roles OneLake, SQL, modelo semântico, identidades, conexões, rede e segregação de ambientes. Usar para acesso efetivo, auditoria ou troubleshooting de autorização. Não usar para decidir privacidade jurídica nem conceder acesso sem owner e aprovação.
---

# Fabric Security

## Fluxo obrigatório

1. Confirmar cliente, ambiente, recurso, identidade solicitante, finalidade, duração, owner e aprovação.
2. Inventariar todos os caminhos de acesso ao dado e separar plano de controle, item, OneLake e compute.
3. Calcular acesso efetivo antes da mudança com [references/permission-model.md](references/permission-model.md); não inferir por um único papel.
4. Projetar menor privilégio por grupo Entra ou identidade gerenciada, com segregação de função e expiração/revisão.
5. Verificar conexões, segredos, logs, rede, private endpoints e proteção de saída conforme o ambiente.
6. Aplicar mudança somente por capacidade autorizada; confirmar diff e escopo antes de escrever.
7. Executar teste positivo e negativo, registrar evidência e definir revogação/recertificação.

## Regras

- Preferir grupos a concessões individuais; evitar credencial compartilhada e service principal com escopo amplo.
- Papel de workspace não substitui segurança de dado e pode conceder mais do que o necessário.
- Manter segredo fora de código, definição, output, log e evidência.
- Não remover controle de rede para corrigir deploy; validar combinações suportadas e criar handoff.
- Não declarar segurança validada sem teste da identidade e superfície reais de consumo.

## Evidência mínima

Matriz sujeito × recurso × ação × ambiente, origem da concessão, acesso efetivo antes/depois, testes positivo/negativo, owner, validade, risco residual e plano de revogação.

## Entrada

Objetivo, contexto do cliente, ambiente, itens e identidades autorizados, classificação dos dados, permissões atuais, política aplicável, justificativa de acesso e critérios de aceite.

## Saída

Matriz ou configuração de acesso versionável, testes positivos e negativos, documentação, evidências, riscos residuais, premissas, decisões e handoffs.

## Limites

Privacidade/compliance regulatório exige handoff. Concessão administrativa, acesso cross-client, segredo, rede ou PROD exige aprovação humana e ownership adequado.

## Fontes

- Microsoft Learn: [Security in Fabric](https://learn.microsoft.com/en-us/fabric/security/security-overview)
- Microsoft Learn: [OneLake security roles](https://learn.microsoft.com/en-us/fabric/onelake/security/create-manage-roles)
- Microsoft Learn: [CI/CD network security](https://learn.microsoft.com/en-us/fabric/cicd/cicd-security)
