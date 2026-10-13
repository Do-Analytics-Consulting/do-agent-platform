# Padrões Cloud sanitizados

Extraídos de análise estrutural local de três fluxos Cloud: dois relatórios recorrentes (refreshes de datasets e jobs de pipelines) e uma execução por menção no Teams com polling. A análise inspecionou tipos, dependências e limites de controle; não executou nem alterou fluxos. Estes desenhos orientam protótipos em ambiente autorizado, não são definições copiáveis nem prova de execução. Consultar a assinatura atual dos gatilhos e conectores antes de adaptar.

## Relatório periódico: refreshes ou jobs

1. Recorrência configurada para a janela e o fuso acordados; ler uma tabela de configuração autorizada com identificadores substituíveis de clientes e workspaces. Não embutir IDs, URLs ou conexões do fluxo estudado.
2. Para cada configuração, consultar por HTTP as entidades e seus estados, com paginação quando a API exigir. Em loops aninhados, explicitar a entrada, a saída e a dependência `runAfter` de cada ação. Tratar HTTP não sucedido, resposta vazia e registro incompleto como resultados observáveis, sem seguir pelo caminho de sucesso.
3. Classificar estados em sucesso, em andamento, falha e desconhecido; acumular contadores e uma lista de erros sem perder o contexto da entidade. Revisar retry e timeout para evitar contagem duplicada.
4. Ao fim, produzir um resumo único no Teams, com período, totais e erros sanitizados. Usar destino placeholder até o responsável informar equipe, canal ou chat e conferir a conexão.

Para **datasets**, cada entidade é um dataset e a consulta acompanha seu histórico de *refreshes*; classificar o resultado de cada atualização e distinguir ausência de refresh na janela de falha. Para **pipelines**, cada entidade é um pipeline e a consulta acompanha *jobs*; classificar cada execução de job e preservar seu identificador de correlação no artefato de execução, sem expor dados de cliente. Ajustar consulta, resposta e estados à API real; a estrutura comum não torna os esquemas equivalentes.

## Execução solicitada por menção no Teams

1. Receber a menção, conferir remetente e contexto autorizados, normalizar o pedido e triá-lo. Um `Switch` roteia apenas intenções e alvos permitidos; pedidos ambíguos ou não autorizados terminam com resposta sem iniciar operação.
2. Iniciar a operação de pipeline ou dataset com conexão e parâmetros do ambiente escolhido. Guardar o identificador de correlação retornado; sem confirmação de início, seguir para falha e comunicar o motivo sanitizado.
3. Aguardar um intervalo definido para a API e consultar o status em `Until` com **limite de iterações e duração** acordados. Sair em sucesso ou falha terminal; estado desconhecido, HTTP com erro ou resposta vazia seguem tratamento explícito. Ao atingir qualquer limite, sair como timeout e não afirmar sucesso. Os limites observados de 60 iterações e uma hora pertencem ao caso estudado, não são defaults.
4. Comunicar no Teams o alvo, o resultado e a correlação, sem segredo ou corpo HTTP sensível. Revisar `runAfter`, retry e falhas da própria mensagem para que o histórico preserve tanto o resultado da operação quanto eventual falha de comunicação.

## Evidência por estágio

| Estágio | Registrar | O que não comprova |
| --- | --- | --- |
| Definição | Gatilho, parâmetros, ações, dependências, limites, placeholders e `validate_flow` | Conexão, designer ou execução |
| Preflight | Resultado, ambiente, identidade, conexões e referências resolvidas | Entrega da mensagem ou chamada HTTP bem-sucedida |
| Designer | Inspeção humana da estrutura e ajustes de expressão, conector, destino e estado `Stopped` | Execução ponta a ponta |
| Execução controlada | Autorização, histórico, estados, saídas, timeout/falha, destinatário conferido e ajustes humanos | Prontidão para PROD ou publicação |

Revisar especialmente qualquer variável que pareça segredo literal, como `Client_Secret`, sem ler nem copiar seu valor; usar referência segura aprovada. A análise estrutural original não comprovou caminhos `runAfter` para falha, portanto inspecioná-los antes de usar o desenho como protótipo. Sem ambiente e destino autorizados, parar após a evidência estrutural e manter o fluxo em `Stopped`.
