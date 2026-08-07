---
name: fabric-naming
description: Aplica Fabric Naming na Do Analytics. Use quando a demanda envolver fabric naming, sua revisão ou evidências.
---

# Fabric Naming

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Naming.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.

## Padrão de nomenclatura

- Nomear workspace, item e camada com nome de negócio legível, domínio e propósito; o ambiente é controlado pelo workspace/pipeline, não por sufixos contraditórios em objetos internos.
- Usar convenção consistente para Bronze/Silver/Gold e para tabelas de staging, sem expor segredo, cliente indevido ou detalhe transitório no nome.
- Preservar nome e lineage de item publicado ao renomear; documentar mapeamento de rename e dependências consumidoras.

## Fontes

Microsoft Learn — [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle), *Fabric adoption and governance guidance*.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Naming. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
