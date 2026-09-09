# Padrões Dataflow Gen2

## Organização

- **Staging:** conectar, selecionar, filtrar e tipar.
- **Qualidade:** validar chaves, domínio, nulabilidade e erros.
- **Transformação:** aplicar regras de negócio documentadas.
- **Publicação:** adaptar schema e carregar o destino.

Separar queries auxiliares sem carga quando forem somente funções/parâmetros. Nomear passos pelo propósito, não pela ação genérica.

## Folding

Filtrar linhas, selecionar colunas e agregar cedo quando a fonte puder executar. Verificar o plano/indicador disponível e o comportamento real. Passo que interrompe folding pode ser aceitável; registrar impacto e volume. Não alterar semântica apenas para preservar folding.

## Tipos e erros

Definir cultura/timezone quando conversão depender deles. Manter linha rejeitada com motivo e origem. Diferenciar valor ausente, inválido e não aplicável. Mudança de tipo incompatível bloqueia publicação.

## Incrementalidade

Definir coluna, janela, timezone, late arrivals e replay. Confirmar que o destino suporta a estratégia e que refresh repetido não duplica. Reconciliar janela corrente e histórico afetado.

## Destinos

Para cada destination registrar item, tabela, modo, mapping, owner e contrato. Validar objetos auxiliares criados pelo Dataflow e impacto no workspace. Não apagar item auxiliar sem confirmar dependência.

## Diagnóstico de refresh

1. Resolver refresh e versão corretos.
2. Classificar conexão, credencial, gateway/rede, fonte, Power Query, destination ou capacidade.
3. Isolar a primeira query/passo que falha.
4. Verificar alteração de schema/volume desde o último sucesso.
5. Corrigir em DEV e validar destino; não repetir refresh indefinidamente.
