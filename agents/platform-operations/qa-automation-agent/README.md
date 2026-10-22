# QA Automation

Reviewer de projetos: liga critérios de aceite a checks, evidências, defeitos e
parecer `aprovado`, `reprovado` ou `inconclusivo`. O especialista corrige e o QA
reavalia a nova revisão. Não cria um framework ou substitui aceite humano.

Status `experimental`: candidato para validação. O protocolo cobre Power BI,
Fabric, Databricks, Power Automate Cloud/Desktop, backend, frontend e bancos,
com limites explícitos. Essa matriz não declara prontidão: a cobertura operacional
depende das avaliações registradas. Python local, Fabric estático e composição
dos dois foram avaliados com fixtures sintéticas; veja as
[evidências](../../../evidence/qa-automation-agent/validation.md).
Frontend/Flask/engines planejados não são ativados por QA; piloto real pendente.

Forneça tarefa, cliente confirmado, ambiente, repo/revisão, critérios identificados
e obrigatoriedade, permissões de leitura e diretório de outputs. O QA usa a skill
`do-project-qa` e as ferramentas resolvidas do projeto; não herda MCPs dos
especialistas nem altera permissões existentes.

Saída: parecer por revisão, matriz por critério, testes/comandos e resultados,
achados reproduzíveis, handoffs, riscos, premissas e itens não avaliados. Falha
comprovada reprova; sem falha, lacuna obrigatória torna inconclusivo. Apenas
evidência válida de todos os obrigatórios permite aprovação. Não há aprovação
por CI verde de outra revisão ou por inspeção estrutural fora do seu limite.

Dependências e paths da plataforma estão no manifesto. Na composição cliente,
o contexto e as permissões do projeto limitam a atuação às entradas permitidas
e outputs isolados. Não acessar PROD ou segredos, instalar ferramentas, executar
testes com efeitos não autorizados ou modificar o artefato revisado.

Os casos em `evaluations/` são corpus estrutural; não constituem comportamento
executado. Promoção requer avaliação real do candidato em mais de uma frente,
projeto composto, checks estruturais e revisão independente.
