---
name: fabric-architecture
description: Aplica Fabric Architecture na Do Analytics. Use quando a demanda envolver fabric architecture, sua revisão ou evidências.
---

# Fabric Architecture

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Architecture.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Definir o fluxo ponta a ponta: origem/ingestão → armazenamento em OneLake → transformação → camada de consumo, com owner e SLA de cada fronteira.

## Decisões de arquitetura

- Começar pelo produto de dado e pela necessidade de consumo, não pelo item Fabric. Selecionar Lakehouse para dados Delta e engenharia, Warehouse para consumo SQL governado, e semantic model para consumo analítico.
- Usar workspace como fronteira de colaboração e segurança; separar DEV/HML/PROD e evitar compartilhar credenciais ou conexões entre ambientes.
- Preferir dado em OneLake e formatos abertos; justificar toda cópia adicional, atalho ou duplicação de dado.
- Registrar dependências, identidade de execução, região, capacidade, custo esperado, retenção e recuperação antes da implementação.

## Fontes

Microsoft Learn — [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle), [Fabric security](https://learn.microsoft.com/en-us/fabric/security/security-overview).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Architecture. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
