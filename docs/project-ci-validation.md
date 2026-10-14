# CI por projeto

O Do Agent materializa um perfil de CI versionado no repositório do projeto por ação explícita. O primeiro perfil, `power-bi`, cobre a estrutura de um projeto PBIP, o parsing dos arquivos TMDL e uma varredura de segredos. Os arquivos gerados ficam no projeto e passam pela PR normal; `compose` não instala CI.

## Fluxo

1. O responsável confirma cliente, ambiente e perfil. O comando `ci` consulta o snapshot versionado da plataforma e apresenta os destinos propostos sem escrever arquivos.
2. O projeto deve permitir explicitamente leitura e escrita nesses destinos em `.ai/permissions.yaml`. O template padrão não permite `.github/**` ou scripts de CI.
3. `--approve-profile power-bi --expected-commit <snapshot_commit>` aplica apenas o perfil planejado no mesmo commit. Arquivos idênticos são preservados. Se algum destino existir com conteúdo divergente, a operação para sem substituir arquivos; o conflito é resolvido pelo responsável.
4. A PR do projeto dispara o workflow local. O Codex pode consultar a execução durante a sessão de desenvolvimento e investigar logs; o runner não chama modelos.

O perfil é distribuído pelo commit do snapshot da plataforma. Projetos que já receberam arquivos não são atualizados silenciosamente: uma versão nova é revisada como mudança própria.

## Cobertura do perfil Power BI

- Estrutura PBIP: referências de relatório/modelo, JSON, TMDL presente e consistência das páginas. Uma página pode ser removida se `pageOrder`, arquivos e páginas ativa/inicial continuarem coerentes.
- TMDL: app .NET 8 chama `TmdlSerializer.DeserializeDatabaseFromFolder` do pacote `Microsoft.AnalysisServices` 19.118.3.0. A [documentação Microsoft](https://learn.microsoft.com/en-us/analysis-services/tmdl/tmdl-how-to?view=sql-analysis-services-2025) descreve os erros de sintaxe e metadados que a desserialização detecta.
- Segredos: Gitleaks CLI no workflow, sem `gitleaks-action`.

Esses checks não executam DAX, não consultam fontes, não validam regras de negócio e não publicam Power BI. Falta de ferramenta, parser ou configuração é falha de CI, não sucesso.

## Evidência de origem

O perfil foi reescrito a partir do [piloto PBIP](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/tree/ba7744585f5fed56c069a3c5e5008a988d4bb7c6). A [PR #2](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/pull/2) foi integrada; [os três jobs passaram no PR](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/actions/runs/38607311338) e [após o merge](https://github.com/Do-Analytics-Consulting/futfanatics-pbip-ci-pilot-20261014/actions/runs/38610476457). A execução do PR incluiu uma mutação de TMDL inválido e confirmou falha do parser. Isso prova os checks no piloto; a materialização em outro projeto exige validação separada.

O pacote Microsoft é referenciado via NuGet e não é redistribuído pela plataforma. Seu [registro oficial](https://api.nuget.org/v3/catalog0/data/2026.10.09.07.16.15/microsoft.analysisservices.19.118.3.json) aponta para termos de licença Microsoft. Dependências externas do workflow devem ter referências imutáveis conforme a [orientação de segurança do GitHub](https://docs.github.com/en/actions/reference/security/secure-use).
