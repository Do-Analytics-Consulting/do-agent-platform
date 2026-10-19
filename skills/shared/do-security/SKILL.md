---
name: do-security
description: Revisa ameaças, dados sensíveis, permissões e limites de confiança de uma mudança Do. Use antes de entregar código, automação, integração ou acesso de cliente.
---

# Do Security

## Procedimento

1. Confirme cliente, ambiente, dados envolvidos, atores, ferramentas e caminhos autorizados. Leia `.ai/permissions.yaml` e a política de ownership aplicável.
2. Desenhe o fluxo de dados entre usuário, agente, repositório, MCP e serviço externo. Marque onde entram dados não confiáveis e onde uma operação pode escrever.
3. Para cada fronteira, verifique autenticação, autorização, menor privilégio, isolamento entre clientes e ambientes, validação de entrada, logs e tratamento de falhas.
4. Confira se segredos ficam fora de prompts, arquivos, logs e evidências. Use nomes de variáveis ou referências, nunca valores. Se um segredo aparecer, interrompa a entrega e indique rotação e remoção pelo responsável.
5. Revise dependências, scripts de instalação e comandos externos pela origem, versão e efeito. Um MCP configurado não prova que a identidade ou o recurso remoto está correto.
6. Registre achados com cenário reproduzível, impacto, evidência e correção sugerida. Bloqueie escrita em PROD, cruzamento de cliente, ampliação de permissão e exposição de segredo.

## Saída e aceite

Entregue ameaça, controle existente, lacuna e responsável; testes negativos para fronteiras alteradas; riscos residuais e premissas. Aceite somente quando cada operação sensível tiver identidade, alvo, permissão e ambiente demonstrados. Encaminhe correções de outro domínio ao especialista; o revisor não as aplica silenciosamente.

Exemplo: um projeto DEV com MCP configurado para um endpoint PROD fica bloqueado mesmo que `.ai/project.yaml` diga `dev`. A evidência precisa identificar o alvo efetivo sem expor a URL privada ou a credencial.
