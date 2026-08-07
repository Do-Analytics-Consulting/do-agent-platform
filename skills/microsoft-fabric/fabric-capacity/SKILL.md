---
name: fabric-capacity
description: Aplica Fabric Capacity na Do Analytics. Use quando a demanda envolver fabric capacity, sua revisão ou evidências.
---

# Fabric Capacity

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Capacity.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Medir demanda, consumo, pico, throttling e custo antes de recomendar SKU, escala ou arquitetura alternativa.

## Decisão de capacidade

- Capacidade é compartilhada entre workloads; avaliar padrão de uso, simultaneidade, janelas de refresh/execução e criticidade de cada produto de dado.
- Usar medição histórica para diferenciar limitação de capacidade, query ineficiente, volume excessivo e erro de desenho. Não escalar como primeiro remédio.
- Definir alertas, owner e ação para throttling, falhas e previsão de custo; pausar ou redimensionar apenas com impacto e retomada documentados.
- Relacionar requisito de consumo, segurança e recuperação à capacidade escolhida, sem congelar preços ou SKUs no procedimento.

## Fontes

Microsoft Learn — [Reliability in Fabric](https://learn.microsoft.com/en-us/fabric/security/reliability-fabric), *Microsoft Fabric Capacity Metrics app*.

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Capacity. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
