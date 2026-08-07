---
name: fabric-warehouse
description: Aplica Fabric Warehouse na Do Analytics. Use quando a demanda envolver fabric warehouse, sua revisão ou evidências.
---

# Fabric Warehouse

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Warehouse.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Modelar distribuição, particionamento e estatísticas pelo Fabric Warehouse.
7. Não presumir índices/constraints de SQL Server ou PostgreSQL.

## Padrão de Warehouse

- Definir grão, chave de negócio, retenção, consumidor e padrão de consulta antes de criar tabela.
- Modelar dimensões e fatos para consumo analítico, com tipos adequados e carga incremental/reconciliável. Não transportar OLTP normalizado sem avaliar uso.
- Tratar constraints e relações declaradas como metadados de qualidade conforme o comportamento do Fabric; ainda validar unicidade e integridade na carga.
- Medir plano/tempo de consulta e volume antes de alterar distribuição, particionamento ou estrutura.

## Fontes

Microsoft Learn — *Fabric Warehouse documentation*, [Fabric permission model](https://learn.microsoft.com/en-us/fabric/security/permission-model).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Warehouse. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
