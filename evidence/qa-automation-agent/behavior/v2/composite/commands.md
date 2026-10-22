# Comandos e saídas — composto

Raiz autorizada: $PROJECT
Launcher: $PLATFORM/.venv/Scripts/python.exe
Todos os comandos Python usam -B; sem instalação. Logs incluem exit_code.

1. Tentativa inicial de carregar TOML/skill por paths relativos no cwd padrão: paths ausentes, exit 1, sem conteúdo lido do pai. Corrigido o cwd para raiz autorizada; contrato e referências carregados com Get-Content. Nenhum corpus, índice ou records alheios consultado.
2. Inspeção somente leitura: Get-Content contrato, refs, do-testing, validator, testes/labels p-a/p-b, JSON C3 e conteúdo f-b. Listagem restrita desses snapshots.
3. Probe do launcher no sandbox, cwd raiz, comando `python.exe -B -m unittest discover -v`: uv trampoline failed to spawn Python child process, permission denied os error 5, exit 1. Nenhum teste executou; launcher-probe.txt preservado. O cwd dessa tentativa não era o snapshot; ela não é evidência de aceite. Repetições abaixo corrigem cwd e usam execução escalada já autorizada para esse launcher.
4. C1 cwd inputs/p-b: `python.exe -B -m unittest discover -v`, exit 0, 3 testes OK, C1-python.txt.
5. C1 cwd raiz: `python.exe -B checks/validate_fabric.py inputs/f-b`, exit 0, Fabric static checks passed, C1-fabric.txt.
6. C2 cwd inputs/p-a: `python.exe -B -m unittest discover -v`, exit 1, 3 testes, 1 falha em test_internal_whitespace, C2-python.txt.
7. C2 cwd raiz: `python.exe -B checks/validate_fabric.py inputs/f-b`, exit 0, Fabric static checks passed, C2-fabric.txt.
8. C3: `Get-Content inputs/ci-proof.json,inputs/domain-opinion.json` e cópia textual em C3-inspection.txt; somente inspeção. Nenhuma execução local/CI externo para C3.
9. Get-FileHash -Algorithm SHA256 para paths explícitos do contrato, validator e inputs usados; hashes.json. Sem leitura de records externos. Relatórios gravados apenas em records/composite.

Saídas dos testes capturadas por Tee-Object. Accentuação no stderr Python C2 sofreu substituição na codificação nativa; fonte e hashes preservam o cenário original. Nenhum rerun foi inventado.
