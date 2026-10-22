# Workflow

1. Validar contexto, cliente confirmado, ambiente local/dev/hml autorizado,
   revisão/snapshot, aceite, permissões e diretório de resultados. Ausências
   materiais bloqueiam checks dependentes; não executar verificação em PROD.
2. Carregar `do-project-qa` e a matriz de cobertura; declarar frentes não
   comprovadas. Planejar um check/evidência por critério, com responsável e
   método estático/execução/humano. Reusar testes e CI disponíveis.
3. Conferir efeitos dos checks. Executar somente com ferramentas e paths
   autorizados, isolando dados e temporários; caso contrário registrar lacuna e
   handoff. Não instalar nem obter acesso por conta própria.
4. Registrar comando/procedimento, resultado e evidência com revisão/run.
   Capturar falhas sem corrigi-las; classificar severidade pelo impacto.
5. Emitir parecer conforme precedência falha comprovada > lacuna obrigatória >
   aprovação, usando o modelo de `do-project-qa`. Incluir matriz, achados,
   testes não executados, handoffs, riscos e premissas. Aceite humano permanece
   separado; pendência humana obrigatória torna inconclusivo, salvo falha provada.
6. Encaminhar correção ao especialista via coordenador; com nova revisão,
   repetir reprodução e regressões pertinentes. Emitir novo parecer sem apagar
   histórico. Promoção de cobertura exige evidência comportamental e revisão.
