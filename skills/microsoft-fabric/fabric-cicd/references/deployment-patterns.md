# Padrões de entrega Fabric

## Matriz por item

Antes de planejar, registrar para cada tipo: suporte a Git, deployment pipeline e API/automação autorizada; formato da definição; dependências; propriedades não versionadas; regras de binding; necessidade de ação manual. Consultar documentação atual — a matriz muda com o produto.

Para Lakehouse, conferir a matriz atual de [Git e deployment pipelines](https://learn.microsoft.com/en-us/fabric/data-engineering/lakehouse-git-deployment-pipelines) antes de prometer o que será promovido. Git e deployment carregam definições/metadados suportados; não restauram os dados das tabelas ou arquivos. Registrar separadamente plano de carga, shortcuts, segurança, conexões e smoke test no destino.

## Ordem típica

1. Pré-requisitos e configuração autorizada do ambiente.
2. Itens de armazenamento/serving.
3. Transformações e notebooks.
4. Orquestração.
5. Modelos e consumidores.
6. Schedules somente após smoke test.

A ordem real vem do grafo de dependências, não desta lista.

## Configuração por ambiente

Externalizar workspace/item IDs, conexões, paths, identidades, URLs, parâmetros e schedules. Resolver no destino por mecanismo suportado e validar que nenhum valor de DEV permaneceu. Segredos ficam em serviço apropriado, nunca no repo.

## Sync e conflito

- Descobrir status local/remoto antes de update ou commit.
- Exportar/inspecionar a definição atual quando houver edição no portal.
- Comparar mudança semântica, não apenas arquivo gerado.
- Tratar exclusão e rename como breaking changes com inventário de consumidores.
- Após sync, confirmar estado do workspace e não apenas retorno da operação.

## Smoke test

Verificar existência, binding, conexão, permissão, execução mínima e saída. Manter schedules desativados até concluir. Para dados, reconciliar um lote controlado; para notebooks/pipelines, acompanhar run terminal.

## Rollback

Rollback pode exigir redeploy da definição anterior, restauração de configuração, compensação de dados ou forward fix. Declarar explicitamente o que não é revertido pelo artefato. Nunca prometer rollback puramente Git quando houve mutação de dados.

### Exemplo de promoção bloqueada

Uma PR altera notebook e Lakehouse, mas o destino ainda aponta para a conexão de DEV. O diff e o deploy de definição podem passar; a promoção permanece bloqueada até resolver a conexão de HML, confirmar identidade e executar um lote controlado com reconciliação. Se o notebook gravou dados incorretos, voltar o commit não desfaz essa escrita: registrar restauração ou correção de dados como ação separada, com owner e evidência.
