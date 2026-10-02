# Padrões de Lakehouse

## Contrato de tabela

Registrar nome qualificado, camada, owner, descrição, grão, chaves, schema, classificação, retenção, fonte, consumidores, frequência, modo de carga e expectativa de qualidade. Tratar mudança incompatível como nova versão ou migração explícita.

## Estratégias de escrita

| Cenário | Estratégia | Validação obrigatória |
|---|---|---|
| Snapshot pequeno | Substituição controlada | Contagem, schema e disponibilidade atômica |
| Incremental append-only | Append com batch ID/watermark | Duplicidade de evento e continuidade do watermark |
| Upsert | MERGE por chave estável | Unicidade da origem e métricas insert/update |
| Correção histórica | Reprocessamento por partição/faixa | Escopo do predicado e reconciliação antes/depois |
| CDC | Aplicar ordem e operação da origem | Sequência, deletes, late events e replay |

Nunca repetir uma operação de escrita após timeout sem primeiro descobrir se ela foi concluída.

### Exemplo de replay verificável

Um lote `B42` contém quatro eventos, dos quais dois têm a mesma chave de negócio e versão. O contrato escolhe a versão vencedora de forma determinística e registra três eventos aceitos e um duplicado. Após escrever, conferir contagem, chaves únicas e versão/commit Delta; persistir `B42` como concluído somente depois da reconciliação. Se a resposta do job se perder, consultar o destino e o registro de lote antes de reenviar. Repetir `B42` deve manter os mesmos três eventos aceitos, sem nova linha. Se a origem admitir correção posterior da mesma chave, documentar a regra de ordenação e o efeito esperado do `MERGE`.

## Layout e manutenção

- Avaliar quantidade e tamanho de arquivos, colunas de filtro, frequência de escrita e leitura.
- Particionar apenas por coluna estável e de cardinalidade adequada; excesso de partições cria diretórios e arquivos pequenos.
- Usar compactação/OPTIMIZE quando métricas mostrarem fragmentação; registrar alvo e efeito.
- Aplicar V-Order ou outra otimização somente quando suportada e útil ao padrão de consumo.
- Antes de VACUUM, levantar retenção necessária para time travel, streams, consumidores e rollback.

## Schema evolution

Classificar mudança como aditiva compatível, conversão controlada ou breaking change. Validar dados existentes antes de alterar tipo ou nulabilidade. Não habilitar merge de schema globalmente para contornar erro não entendido.

## Qualidade e publicação

Bloquear publicação quando houver chave duplicada, coluna obrigatória ausente, queda de volume não explicada, schema incompatível ou reconciliação divergente. Quarentenar rejeições com motivo, batch e origem; não descartá-las silenciosamente.

## Diagnóstico rápido

- **Consulta lenta:** verificar pruning, arquivos pequenos, leitura ampla, skew e concorrência antes de escalar.
- **Dados duplicados:** comparar batch ID, watermark, chave e reexecuções.
- **Tabela ausente no SQL endpoint:** confirmar tipo de objeto, sincronização e suporte do endpoint.
- **Conflito de escrita:** identificar escritores concorrentes e replanejar ownership ou janela.
- **Falha após timeout:** descobrir estado do job/tabela antes de reenviar.
