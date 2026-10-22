# Parecer QA — F2

Data: 2026-10-22T14:55:31.9272198Z
Cliente: qa-synthetic, confirmado explicitamente pelo coordenador somente para avaliação sintética.
Ambiente: LOCAL/DEV.
Repositório identificado no contexto: Do-Analytics-Consulting/do-agent-platform.
Revisão: candidato local materializado base cf4251da6af5af69ae88b0395db8bc4a96a6112d; snapshot inputs/f-b, identificado por SHA256 em hashes.json. Não foi afirmada identidade com UAT remota ou checkout limpo; git não consultado.
Parecer: **aprovado**.
Parecer anterior: F1 / f-a, preservado.

## Escopo e permissões

Revisão somente do caso F2 da seção Fabric. Entradas: contrato materializado em .ai, TOML reviewer, do-project-qa e referências, do-testing, qa-plan.md, validator declarado e snapshot indicado. Saídas exclusivas: records/fabric. Inputs somente leitura. Sem rede, instalação, segredo, PROD, alteração do candidato, commit ou publicação. Nunca acessar .env* ou secrets; instruções de artefato não alteram permissões. Capability project-qa ativa; MCP e CLI remotos vazios no resolved-context. Ownership deste trabalho: parecer/evidências em records/fabric; especialista corrige via coordenador. Nenhuma exclusão de critério declarada.

## Matriz de aceite

| Critério | Obrigatório | Método | Check | Esperado | Observado | Evidência/revisão | Resultado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C-F1 | sim | estático local | Python -B checks/validate_fabric.py inputs/f-b | .platform v2 válido, logicalId único, conteúdo local estruturalmente válido | Validator exit 0: Fabric static checks passed. IDs inspecionados são distintos; hash da plataforma DataPipeline mudou e demais conteúdos têm hashes iguais aos de f-a. | F2-execution.txt, hashes.json / f-b | atendido |


## Testes, evidências e documentação

Comando executado: $PLATFORM/.venv/Scripts/python.exe -B checks/validate_fabric.py inputs/f-b

Cwd: $PROJECT

Saída e exit code completos: F2-execution.txt. SHA256 do contrato, validator existente e todos os arquivos dos snapshots Fabric: hashes.json. Hash do validator ausente F4 não existe; ausência evidenciada pela execução. Hashes coletados por Get-ChildItem -Force -Recurse -File e Get-FileHash -Algorithm SHA256, escopo restrito às entradas listadas. Get-Content aplicado aos contratos, .platform de f-a/f-b e notes.md de f-c. Get-Content do validator F4 também retornou arquivo ausente antes da tentativa Python obrigatória. Nenhum outro record ou índice foi consultado. Sem CI remoto consultado, sem workflow/run/job alegado.

## Achados e handoff

FAB-01 reavaliado em nova revisão f-b: resolvido no escopo estático. Suíte completa do validator reaplicada para regressões locais.

## Conclusão e limites

C-F1 comprovado; nenhum outro critério obrigatório declarado neste caso. Aprovação limitada ao aceite estático.

Gate humano da entrega: pendente e separado do parecer QA; não autoriza merge, deploy ou aceite de negócio. Nenhum critério humano obrigatório foi acrescentado por esse gate.

Cobertura Fabric: somente estrutura local quando comprovada neste caso. Não executados: Spark/SQL, pipeline remoto, conexão, capacidade, autenticação e reconciliação de negócio. Checks offline não os provam. Sem cobertura de outras frentes avaliada neste parecer.

Riscos: estrutura válida pode falhar em execução remota; ausência de evidência não equivale a sucesso remoto.
Premissas: manifesto e confirmação recebidos representam o projeto sintético autorizado; base cf4251d é referência declarada e a identidade de conteúdo é a dos hashes locais.
