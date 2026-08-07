---
name: fabric-medallion
description: Aplica Fabric Medallion na Do Analytics. Use quando a demanda envolver fabric medallion, sua revisão ou evidências.
---

# Fabric Medallion

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Medallion.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Documentar contrato de entrada e saída, regra de qualidade e responsável para cada promoção de camada.

## Camadas e gates

- **Bronze** preserva o dado de origem e metadados de ingestão; não aplica regra de negócio destrutiva.
- **Silver** padroniza tipos, chaves, deduplicação e qualidade. Reprocessamentos devem ser idempotentes ou ter estratégia de reconciliação registrada.
- **Gold** entrega entidades, métricas e agregações orientadas ao consumidor; não expor gold como verdade sem owner, definição de negócio e SLA.
- Bloquear promoção se contrato, qualidade, linhagem ou reconciliação de contagem não estiverem comprovados.

## Fontes

Microsoft Learn — [Medallion Lakehouse architecture](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Medallion. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
