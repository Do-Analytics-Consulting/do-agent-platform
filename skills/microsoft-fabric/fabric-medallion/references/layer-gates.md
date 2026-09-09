# Gates das camadas Medallion

| Camada | Contrato | Gate de saída |
|---|---|---|
| Bronze | Payload recebido, origem, batch, timestamp e schema observado | Arquivos legíveis, lote completo, metadata e retenção |
| Silver | Schema canônico, chave, tipos, deduplicação e regras técnicas | Unicidade, nulabilidade, domínio, rejeições e reconciliação |
| Gold | Grão de negócio, entidades/métricas, owner, SLA e consumidores | Definição aprovada, atualidade, integridade, performance e acesso |

## Reconciliação

Registrar por lote: recebidos, válidos, rejeitados, inseridos, atualizados e removidos. A equação precisa fechar ou possuir exceção explicada. Comparar totais de controle e não apenas contagem de linhas quando atualizações ou agregações mudarem o grão.

## Replay e correção

- Preservar batch e watermark.
- Corrigir transformação e reaplicar a partir da última camada confiável.
- Não editar Bronze para ocultar erro do produtor.
- Validar consumidores e versões antes de substituir Gold.
- Manter ligação entre execução corretiva e lote original.

## Antipadrões

- Bronze, Silver e Gold com o mesmo conteúdo.
- Gold sem definição de negócio ou owner.
- Regras duplicadas em várias camadas sem fonte de verdade.
- Cadeia de shortcuts usada como pipeline de transformação.
- Rejeições descartadas ou convertidas em nulo sem contrato.
- Workspace por camada sem necessidade de segurança ou lifecycle.
