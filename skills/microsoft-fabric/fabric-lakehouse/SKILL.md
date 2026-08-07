---
name: fabric-lakehouse
description: Aplica Fabric Lakehouse na Do Analytics. Use quando a demanda envolver fabric lakehouse, sua revisão ou evidências.
---

# Fabric Lakehouse

## Procedimento

1. Confirmar objetivo, entradas, ambiente e aceite antes de Fabric Lakehouse.
2. Aplicar menor privilégio, isolamento do cliente e separação LOCAL/DEV/HML/PROD.
3. Gerar artefato versionável, testes, documentação, evidências, riscos e premissas.
4. Bloquear destruição ou produção até aprovação humana.
5. Encaminhar itens fora do escopo por handoff.
6. Definir zona, tabela/arquivo, formato, grão, owner, retenção e consumidor antes de gravar dados.

## Padrão de Lakehouse

- Usar tabelas Delta para dados estruturados que exigem transação, evolução controlada e consumo SQL; usar Files apenas para dados brutos, intercâmbio ou formatos que ainda não devem virar tabela.
- Manter dados de origem imutáveis na zona raw e promover somente dados validados. Não sobrescrever bronze para "corrigir" dado de origem.
- Definir particionamento somente quando o volume, padrão de leitura e manutenção justificarem; particionar demais cria arquivos pequenos e piora operação.
- Validar schema, contagem, duplicidade de chave e carga incremental antes de expor tabela para consumo.

## Fontes

Microsoft Learn — [Data lifecycle in Fabric](https://learn.microsoft.com/en-us/fabric/fundamentals/data-lifecycle), [Medallion Lakehouse architecture](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture).

## Entrada

Objetivo, contexto do cliente, ambiente, artefatos autorizados, restrições e critérios de aceite.

## Saída

Artefato, testes, documentação, evidências, riscos, premissas, decisões e handoffs.

## Limites

Atuar apenas em Fabric Lakehouse. Não acessar PROD, ampliar permissões, expor segredos, modificar paths proibidos ou substituir aprovação humana. Precedência: segurança; cliente; ambiente; tecnologia; padrões Do; skill; decisão livre.
