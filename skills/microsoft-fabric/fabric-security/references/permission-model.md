# Modelo de permissão Fabric

## Camadas de autorização

1. **Tenant/capacidade:** habilita recursos e administração; não concede automaticamente dado.
2. **Workspace:** controla colaboração e criação/gestão de itens.
3. **Item:** permite descobrir, ler, compartilhar ou escrever o item específico.
4. **OneLake:** delimita tabela/pasta e leitura/escrita no dado suportado.
5. **Compute/data plane:** SQL, semantic model, Spark ou origem do shortcut pode aplicar controle próprio.
6. **Fonte externa/conexão:** autenticação e autorização permanecem necessárias.

Avaliar a união e a interseção dos caminhos aplicáveis. Um usuário pode chegar ao mesmo dado por interfaces diferentes com resultados distintos.

## Processo de concessão

- Definir ação mínima: descobrir, ler, executar, escrever, compartilhar ou administrar.
- Selecionar grupo/identidade estável e owner.
- Limitar ambiente, item/path e duração.
- Identificar concessões herdadas ou alternativas que tornem o novo controle ineficaz.
- Testar com identidade autorizada e identidade de controle sem acesso.
- Agendar revisão e registrar revogação.

## Segredos e identidades

Preferir identidade gerenciada, workload identity ou conexão governada quando suportado. Nunca registrar valor do segredo. Validar audiência, tenant e ambiente da identidade; credencial válida não implica autorização no recurso.

## Troubleshooting

| Sintoma | Verificar primeiro |
|---|---|
| Usuário vê item mas não lê dado | Item, OneLake e compute |
| Notebook funciona interativo e falha no pipeline | Identidade efetiva da execução |
| Shortcut falha | Acesso e disponibilidade na origem |
| Deploy falha com rede protegida | Combinação suportada e caminho de rede |
| Revogação parece ineficaz | Outra role, grupo, compartilhamento ou cache/token |

## Evidência segura

Registrar IDs ou nomes necessários e mascarados, nunca token, senha, chave ou payload de cliente. Capturas e logs devem ser mínimos e permanecer no repositório isolado do cliente.
