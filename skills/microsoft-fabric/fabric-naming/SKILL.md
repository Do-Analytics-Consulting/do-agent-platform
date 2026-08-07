---
name: fabric-naming
description: Definir, revisar e migrar convenções de nomes para workspaces, itens, schemas, tabelas, notebooks, pipelines, parâmetros e camadas Microsoft Fabric. Usar para governança, legibilidade, descoberta e prevenção de colisões. Não usar para renomear item publicado sem análise de dependências e plano de compatibilidade.
---

# Fabric Naming

## Fluxo obrigatório

1. Confirmar cliente, domínio, ambiente, tipos de item, restrições técnicas, consumidores e owner da convenção.
2. Inventariar nomes existentes e colisões antes de propor padrão.
3. Definir vocabulário e composição com [references/naming-rules.md](references/naming-rules.md); usar apenas segmentos que ajudem humanos e automação.
4. Validar caracteres, tamanho, unicidade, casing e comportamento do tipo de item.
5. Para rename, mapear dependências, Git, bindings, shortcuts, código, schedules e consumidores.
6. Produzir mapa antigo → novo, ordem de migração, compatibilidade, testes e rollback.

## Regras

- Preferir significado de negócio, domínio e propósito; evitar abreviação obscura e detalhe transitório.
- Representar ambiente na fronteira escolhida pela arquitetura; não repetir DEV/PROD de modo contraditório dentro do objeto.
- Não incluir nome indevido de cliente, dado sensível, segredo, pessoa ou identificador técnico instável.
- Nomes de tabelas e colunas expressam semântica, não implementação.
- Convenção deve aceitar exceção documentada quando limitação do produto exigir.

## Evidência mínima

Convenção, exemplos positivos/negativos, inventário de colisões, mapa de rename, dependências, testes e decisão de exceções.

## Entrada

Objetivo, contexto do cliente, ambiente, convenções existentes, itens autorizados, domínio, dependências, restrições de compatibilidade e critérios de aceite.

## Saída

Convenção e plano de nomenclatura versionáveis, testes de colisão e referências, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Rename é mudança potencialmente breaking; não executar fora de DEV nem remover alias/compatibilidade sem aprovação e validação de consumidores.

## Fontes

- Microsoft Learn: [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle)
