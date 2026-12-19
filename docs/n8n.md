# n8n

O BRaia funciona no nó **AI Agent** do n8n como qualquer modelo compatível com a OpenAI.

## Passo a passo

1. **Suba o modelo** com o Ollama, o llama.cpp ou o LM Studio ([ollama.md](ollama.md), [llama-cpp.md](llama-cpp.md)).
   Se o n8n roda em outra máquina ou no Docker, o servidor do modelo precisa estar acessível na rede (no Docker, `localhost` é o próprio container: use o IP da máquina ou `host.docker.internal`).
2. **Crie a credencial** *OpenAI* no n8n:
   - **API Key:** a chave do seu servidor (`--api-key` do llama.cpp) ou qualquer texto, se ele não pede chave.
   - **Base URL:** `http://IP_DO_SERVIDOR:8080/v1` (llama.cpp), `http://IP_DO_SERVIDOR:11434/v1` (Ollama) ou `http://IP_DO_SERVIDOR:1234/v1` (LM Studio).
3. **Monte o fluxo:** gatilho (*Chat Trigger* para testar, ou o webhook do seu WhatsApp) → **AI Agent** → no campo *Chat Model*, o nó **OpenAI Chat Model** com a credencial acima.
4. No *OpenAI Chat Model*, escolha o modelo pelo nome (`braia-4b`, o `--alias` do llama.cpp, ou `braia-startup/braia:4b-v9` no Ollama). Se a lista não aparecer, digite o nome.
5. No **AI Agent**, cole o prompt de sistema ([prompt-de-sistema.md](prompt-de-sistema.md)) com a data e a hora por expressão, por exemplo `{{ $now.setZone('America/Sao_Paulo').toFormat('yyyy-MM-dd HH:mm (cccc)') }}`.
6. Ligue as **ferramentas** no AI Agent: nós de banco de dados, planilha, HTTP Request ou *MCP Client Tool*. O BRaia escolhe qual chamar.

## Dicas

- Tenha sempre uma ferramenta de passar para a equipe (pode ser um nó que manda mensagem para o grupo da equipe).
- Use memória de conversa (*Simple Memory*, Redis ou Postgres) por número de telefone, para o modelo lembrar o que o cliente já disse.
- Teste com conversas reais do seu negócio antes de ligar no WhatsApp de verdade.

## Quer pronto?

Montar o atendimento completo (WhatsApp, memória, comandos do dono, resumo do dia, passagem para a equipe) dá trabalho. O atendente BRaia já vem pronto para o n8n, em [braia.ia.br](https://braia.ia.br), e roda com este modelo.
