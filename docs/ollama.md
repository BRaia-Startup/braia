# Ollama

O jeito mais simples de rodar o BRaia no Windows, no Linux ou no Mac.

## 1. Instalar e rodar

Instale o Ollama em [ollama.com/download](https://ollama.com/download) e rode:

```bash
ollama run braia-startup/braia:4b-v9
```

Tags disponíveis em [ollama.com/BRaia-Startup/braia](https://ollama.com/BRaia-Startup/braia):

| Tag | Modelo |
|---|---|
| `4b-v9` (fixa) · `4b` · `latest` | BRaia 4B v9, `Q4_K_M` |
| `12b-v9` (fixa) · `12b` | BRaia 12B v9, `Q4_K_M` |

Use a tag fixa (`4b-v9`) em produção: as tags `4b`, `12b` e `latest` passam a apontar para a próxima versão quando ela sair.

## 2. Desligar o raciocínio

O BRaia foi treinado para responder direto, sem bloco de raciocínio. No terminal do Ollama:

```
/set nothink
```

Pela API, mande `"think": false`.

## 3. Usar pela API

O Ollama serve a API compatível com a OpenAI em `http://localhost:11434/v1`:

```bash
curl http://localhost:11434/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "braia-startup/braia:4b-v9",
    "messages": [
      {"role": "system", "content": "Você é BRaia, assistente virtual da Loja Exemplo. Data/hora: 2026-12-19 10:30 (sábado)."},
      {"role": "user", "content": "boa tarde, vcs abrem que horas amanhã?"}
    ]
  }'
```

Os [exemplos em Python](../exemplos/python/) funcionam com o Ollama trocando a URL para `http://localhost:11434/v1` e o modelo para `braia-startup/braia:4b-v9`.

## Dicas

- No CPU, sem placa de vídeo, o 4B gera cerca de 8 tokens por segundo; a 1ª resposta demora mais porque carrega o modelo.
- O 12B precisa de pelo menos 10 GB de memória livre.
- Imagem e áudio ainda não foram testados pelo Ollama.
