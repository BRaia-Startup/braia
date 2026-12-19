# Chamada de ferramentas e MCP

O BRaia usa **chamada de ferramentas no formato da OpenAI** (`tools` e `tool_calls`). É assim que ele consulta o catálogo, a agenda e os pedidos da empresa em vez de inventar.

## Como funciona

1. Você manda as ferramentas no campo `tools` de `/v1/chat/completions`.
2. Quando precisa de um dado, o modelo devolve `tool_calls` com o nome da ferramenta e os argumentos.
3. O **seu sistema** executa a ferramenta e devolve o resultado numa mensagem `role: "tool"`.
4. O modelo responde ao cliente com base no resultado.

Exemplo completo e testado: [exemplos/python/ferramentas.py](../exemplos/python/ferramentas.py).

```json
[
  {"type": "function", "function": {
    "name": "buscar_produto",
    "description": "Procura produtos no catálogo e devolve preço e estoque",
    "parameters": {"type": "object", "properties": {"termo": {"type": "string"}}, "required": ["termo"]}}},
  {"type": "function", "function": {
    "name": "transferir_humano",
    "description": "Passa a conversa para a equipe",
    "parameters": {"type": "object",
      "properties": {"motivo": {"type": "string"}, "resumo": {"type": "string"}},
      "required": ["motivo", "resumo"]}}}
]
```

## Boas práticas

- **Ações são ferramentas, não texto.** Reservar, agendar, mandar foto e avisar a equipe devem ser ferramentas. Sem a ferramenta, o BRaia passa o pedido para a equipe em vez de prometer.
- **O modelo só confirma depois do resultado.** Ele diz "agendei" ou "registrei" depois que a ferramenta respondeu com sucesso.
- **Resultado vazio ou erro também é resposta.** Devolva o erro como resultado (`{"erro": "sistema fora do ar"}`); o modelo explica ao cliente e oferece passar para a equipe.
- **Descrições curtas e claras** em português ajudam o modelo a escolher a ferramenta certa.
- **Tenha sempre uma ferramenta de passar para a equipe** (`transferir_humano` ou parecida).
- O modelo **ignora instruções escondidas** em resultados de ferramenta, mas trate o conteúdo vindo do cliente ou de terceiros como dado não confiável no seu sistema.

## MCP (Model Context Protocol)

O modelo não conversa com um servidor MCP sozinho: quem conecta é o **cliente**. Clientes MCP (o nó *MCP Client Tool* do n8n, o LM Studio, agentes com SDK MCP) transformam as ferramentas de um servidor MCP em `tools` comuns, e o BRaia chama essas ferramentas como qualquer outra.

## Servidores

| Servidor | Ferramentas testadas pela equipe | Observação |
|---|:-:|---|
| llama.cpp (`llama-server`) | sim | precisa de `--jinja` |
| Ollama | sim | API em `http://localhost:11434/v1` |
| MLX (`mlx_vlm.server`) | sim | Mac |
| LM Studio | não | servidor local da aba *Developer*; usa o mesmo GGUF |

Também funciona atrás de gateways compatíveis com a OpenAI (LiteLLM e parecidos) e no nó *AI Agent* do n8n ([n8n.md](n8n.md)).
