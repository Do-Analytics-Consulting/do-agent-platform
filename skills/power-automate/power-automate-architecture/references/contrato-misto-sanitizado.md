# Contrato misto sanitizado: falha Desktop para Cloud

Exemplo de desenho para um bot PAD que encontra erro, envia um evento a um webhook Cloud e produz aviso no Teams. Todos os valores são placeholders; o exemplo não contém endpoint, identidade, ID ou dados de cliente e não comprova execução.

| Campo | Contrato proposto |
| --- | --- |
| Gatilho | O tratador de falhas do subfluxo Desktop emite um evento; o Cloud recebe esse evento no webhook do ambiente autorizado. |
| Entrada | `correlation_id` (operação), `event_id` (tentativa/evento), `occurred_at`, `environment`, `bot_name`, `error_code`, `summary` sanitizado. Validar campos e tamanho no receptor. |
| Saída imediata | Cloud responde apenas recebimento ou rejeição verificável. Essa resposta não significa que a mensagem Teams foi entregue. |
| Saída operacional | Cloud registra o resultado do processamento e envia ao canal Teams autorizado uma mensagem com correlação, bot, horário e resumo sanitizado. |
| Identidade | Desktop usa identidade de envio aprovada para esse cliente e ambiente; Cloud valida o chamador e usa conexão Teams própria do mesmo escopo. A credencial fica fora do Markdown e dos logs. |
| Correlação | O mesmo `correlation_id` aparece no evento Desktop, no histórico Cloud e no aviso Teams; `event_id` permite reconhecer repetição sem aviso duplicado. |
| Falha | Desktop aplica timeout e retry limitado; se não obtiver aceite, registra fila/pendência local e aciona o responsável. Cloud rejeita entrada inválida, registra erro de conector e avisa o operador pelo canal alternativo definido no projeto. |
| Responsáveis | Especialista Desktop: captura do erro, envio e pendência local. Especialista Cloud: webhook, validação, deduplicação e Teams. Operador: confirmar correlação e tratar incidentes. Segurança/infraestrutura: autenticação e rede. |

## Verificação antes de considerar integrado

1. Registrar separadamente colagem Robin, calibração e execução do PAD; definição, preflight, designer e execução Cloud.
2. Em ambiente não produtivo autorizado, provocar uma falha sanitizada, localizar o mesmo `correlation_id` nos dois históricos e no Teams, e conferir o destinatário.
3. Repetir o mesmo `event_id`, simular indisponibilidade do webhook e do Teams, e registrar se houve duplicidade, perda ou pendência. Não marcar integração comprovada sem essas observações.

**Premissas:** webhook e Teams são permitidos no ambiente escolhido; existe um destino autorizado e responsáveis definidos. Se qualquer premissa falhar, registrar impedimento e fazer handoff; não substituir por endereço ou conta de outro ambiente.
