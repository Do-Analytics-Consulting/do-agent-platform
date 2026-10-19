# Prova de prontidão para validação técnica DAX

Data: 2026-10-19. Cliente Do Analytics, ambiente local de teste. Esta etapa investiga
uma ampliação do CI Power BI; não entrega um novo gate DAX.

## Resultado

O caminho offline do MCP Power BI Modeling disponível nesta sessão **não atende ao
aceite da validação DAX**. Ele carrega metadados com expressões inválidas e a operação
`dax_query_operations.Validate` recusa conexões offline, inclusive com expressão válida.
Esse erro de capacidade não é detecção de erro DAX.

O novo Tabular Editor CLI documenta análise semântica local, mas sua versão preview
expira em **31/10/2026**, exige conta para download e o fabricante contraindica uso em
CI/CD de produção durante o preview. Não foi instalado, autenticado ou executado nesta
prova. Não será acrescentado como dependência do perfil distribuído neste momento.
[Condições oficiais do preview](https://docs.tabulareditor.com/en/features/te-cli/te-cli.html),
[instalação](https://docs.tabulareditor.com/en/features/te-cli/te-cli-install.html).

## Prova executada

Quatro arquivos BIM sintéticos usam apenas uma tabela `Sales`, uma coluna `Amount`
e medidas locais. A partição contém uma expressão M literal com duas linhas, sem fonte
externa. A partição não foi executada. Nenhum servidor, workspace, fonte, credencial
ou dado de cliente foi acessado. As conexões offline da prova foram desconectadas.

| Fixture | Expressão relevante | Carregar BIM | Metadado da medida | Validar DAX |
| --- | --- | --- | --- | --- |
| `valid.bim` | `SUM('Sales'[Amount])` | Aceito | `Ready`, erro vazio | Conexão offline não suportada |
| `missing-column.bim` | `SUM('Sales'[Missing])` | Aceito | `Ready`, erro vazio | Conexão offline não suportada |
| `invalid-syntax.bim` | `SUM(` | Aceito | `Ready`, erro vazio | Conexão offline não suportada |
| `circular.bim` | `Total` usa `Other`, que usa `Total` | Aceito | `Ready`, erro vazio para `Total` | Conexão offline não suportada |

O estado `Ready` retornado pelo metadado offline não pode aprovar DAX. O teste de
referência ausente cobriu coluna; referências a tabela/medida ausente e rejeição de
argumentos incompatíveis ainda precisam de prova com o validador escolhido.

Evidências: [requisições e respostas observadas](evidence/power-bi-dax-readiness/observed-results.json),
[válido](evidence/power-bi-dax-readiness/valid.bim),
[coluna ausente](evidence/power-bi-dax-readiness/missing-column.bim),
[sintaxe inválida](evidence/power-bi-dax-readiness/invalid-syntax.bim) e
[ciclo](evidence/power-bi-dax-readiness/circular.bim).
O MCP não informou sua versão de pacote nessas respostas; o resultado se limita à
instalação observada, não a todas as versões ou a outras ferramentas.

## Como repetir

Em uma instalação do Power BI Modeling MCP com suporte a arquivos BIM:

1. Para cada fixture, chamar `connection_operations` com `operation: ConnectBimFile`
   e `bimFilePath` igual ao caminho absoluto da fixture no checkout.
2. Usar o `connectionName` retornado em `measure_operations`, `operation: Get`,
   `references: [{tableName: Sales, name: Total}]`.
3. Chamar `dax_query_operations` com `operation: Validate`, o mesmo `connectionName`,
   `query: EVALUATE ROW("Total", [Total])` e `timeoutSeconds: 10`.
4. Registrar o resultado e desconectar somente essa conexão por nome, sem salvar ou
   tentar operações contra conexões preexistentes.

As respostas registram os caminhos originais da execução; substituí-los pelos caminhos
locais ao repetir. Nenhuma fixture deve ser publicada no modelo de um cliente.

## Opções avaliadas

- **TOM/TMDL atual:** desserialização valida estrutura/metadados. A documentação
  descreve expressões DAX/M como texto; isso não comprova compilação DAX. A prova BIM
  acima não executou o parser TMDL do workflow existente.
  [Documentação Microsoft](https://learn.microsoft.com/en-us/analysis-services/tmdl/tmdl-overview).
- **Tabular Editor 2:** `-SC` verifica schema de fontes Provider; não substitui um
  compilador DAX. Os erros DAX de deployment reportados com `-E` dependem de um servidor
  Analysis Services. A ferramenta não foi instalada nem executada nesta prova.
  [CLI oficial](https://docs.tabulareditor.com/en/features/Command-line-Options.html).
- **Tabular Editor CLI preview:** candidato a experimento posterior, com limitações de
  distribuição acima. A cobertura de ciclos também precisa ser comprovada por execução.
  [Comando validate](https://docs.tabulareditor.com/en/features/te-cli/te-cli-commands.html#validate).

## Próxima decisão e aceite restante

Selecionar um ambiente de engine de teste isolado, por exemplo SSAS Tabular ou um
workspace DEV apropriado para um modelo temporário, e confirmar acesso, compatibilidade,
custo e permissões. Não houve instalação, criação de conta, login, deploy ou nova
permissão externa nesta etapa. Não está comprovado ainda que uma dessas rotas cumpra
todo o aceite nem que cubra recursos exclusivos do Power BI.

Depois da escolha, provar: modelo válido aceito; coluna/tabela/medida ausente,
expressão inválida e ciclo rejeitados; restauração aprovada. Só então definir a integração
com a PR e uma rotina de modelo temporário que valide **o candidato da branch**, sem
depender de um modelo publicado desatualizado. Testar uma consulta no modelo existente
não comprova a compilação do modelo alterado na PR.

Enquanto essa escolha não ocorrer, os checks PBIP/TMDL/segredos existentes continuam com
sua cobertura declarada. Regras de negócio, desempenho e dados permanecem fora deste
incremento. Não introduzir regex como substituto de um parser/compilador DAX.
