# Prontidão de MCPs e owner obrigatório — design

**Spec:** `.specs/features/mcp-readiness-and-owner/spec.md`
**Status:** Proposed

## Decisões

- `mcp/registry.yaml` será a fonte de verdade para metadados legíveis pelo runtime. Os READMEs por domínio continuam sendo a explicação humana e devem apontar para o mesmo modelo.
- O contrato existente `mcp_servers: [id]` permanece estável. A resolução acrescenta uma coleção detalhada, por exemplo `mcp_details`, indexada pelo mesmo ID.
- A inspeção é somente leitura e separa estado declarado do projeto, configuração de cliente encontrada e prontidão inferida. Não executa comando de instalação, login ou conexão remota.
- Compatibilidade de nomes é declarativa: um MCP governado contém seus aliases aceitos. Não haverá normalização por semelhança textual.
- A orientação de instalação é descritiva: identifica kit, documentação e variáveis requeridas. A instalação só poderá ser uma operação futura explícita, sujeita a aprovação humana.
- `owner` é identidade organizacional do projeto, não credencial. Ele entra como argumento obrigatório de bootstrap e é validado contra ausência e placeholders conhecidos.

## Fluxo

```text
catálogo MCP + .ai/capabilities + config MCP local/projeto
                         ↓
                  inventário somente leitura
                         ↓
      mcp_servers (compatível) + mcp_details (estado/orientação)
                         ↓
          .ai/resolved-context.yaml + contrato do agente
```

## Componentes

- `mcp/registry.yaml`: schema e conteúdo de preparação, aliases e documentação de cada MCP ativo.
- `plugins/do-agent/runtime/do_agent.py`: leitura do catálogo, inventário não sensível, classificação de estado, emissão de detalhes e validação de owner.
- `plugins/do-agent/skills/do-agent-bootstrap/SKILL.md`: sequência obrigatória para agentes: inspecionar orientação antes de propor instalação ou autenticação.
- `docs/do-agent-runtime.md` e READMEs de MCP: limites operacionais e preparação por transporte.
- `tests/test_do_agent_runtime.py` e testes de validação: regressões de contrato, aliases, estados, owner e redaction.

## Compatibilidade e migração

- Consumidores existentes de `mcp_servers` não precisam mudar.
- Projetos existentes continuam legíveis, mas `validate` passa a sinalizar owner inválido como bloqueio acionável.
- A ausência de configuração local não desativa uma capability: apenas produz estado de prontidão que impede o agente de alegar que o MCP está disponível sem evidência.
