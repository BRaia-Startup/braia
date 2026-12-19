# llama.cpp e LM Studio (GGUF)

## llama.cpp

Baixe o arquivo `Q4_K_M` (e o projetor de visão, se for mandar imagens):

```bash
pip install -U huggingface_hub
hf download BRaia-Startup/BRaia-4B-v9 braia-4b-v9-Q4_K_M.gguf braia-4b-v9-mmproj-BF16.gguf --local-dir ./braia
```

Suba o servidor:

```bash
export LLAMA_ARG_CHAT_TEMPLATE_KWARGS='{"enable_thinking":false}'
llama-server -m ./braia/braia-4b-v9-Q4_K_M.gguf \
  --mmproj ./braia/braia-4b-v9-mmproj-BF16.gguf \
  --jinja -c 8192 -ngl 99 --alias braia-4b --port 8080
```

No Windows (PowerShell), troque o `export` por `$env:LLAMA_ARG_CHAT_TEMPLATE_KWARGS='{"enable_thinking":false}'`.

- **`--jinja` é obrigatório:** sem ele, as chamadas de ferramenta não funcionam.
- **Raciocínio desligado** (`enable_thinking: false`): o modelo foi treinado para responder direto.
- `-ngl 99` põe tudo na placa de vídeo. Sem placa, tire o `-ngl`.
- `-c 8192` é o contexto. Prompts de atendimento com catálogo grande podem pedir 16k ou 32k (gasta mais memória).
- Para proteger o servidor na rede, use `--api-key SUA_CHAVE` e `--host 0.0.0.0` só se precisar acessar de outra máquina.

A API fica em `http://localhost:8080/v1` (compatível com a OpenAI).

### 12B

```bash
hf download BRaia-Startup/BRaia-12B-v9 braia-12b-v9-Q4_K_M.gguf --local-dir ./braia
llama-server -m ./braia/braia-12b-v9-Q4_K_M.gguf --jinja -c 8192 -ngl 99 --alias braia-12b --port 8080
```

## LM Studio

1. Na busca do LM Studio, procure `BRaia-Startup/BRaia-4B-v9` e baixe o `Q4_K_M`.
2. Carregue o modelo e, nas configurações, deixe o raciocínio desligado.
3. Para usar como servidor, abra a aba *Developer* e ligue o servidor local (API compatível com a OpenAI, normalmente em `http://localhost:1234/v1`).

## Qual quantização escolher

| Memória disponível | Arquivo |
|---|---|
| 8 GB de placa, ou 16 GB de RAM sem placa | `Q4_K_M` (**recomendado**) |
| Sobra memória | `Q6_K` ou `Q8_0` (não ficaram melhores nos testes) |
| Memória apertada | `Q3_K_M` (perde qualidade nas ferramentas) |

Evite o `Q2_K`: quase não chama ferramenta. Comparação completa em [resultados.md](resultados.md).
