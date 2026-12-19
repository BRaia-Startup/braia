# Mac com Apple Silicon (MLX)

No Mac (M1 em diante), o formato MLX é o mais rápido. O BRaia 4B v9 roda bem num Mac de 16 GB.

```bash
pip install -U mlx-vlm huggingface_hub
hf download BRaia-Startup/BRaia-4B-v9 --include "mlx-6bit/*" --local-dir ./braia
python -m mlx_vlm.server --model ./braia/mlx-6bit --port 8080
```

A API compatível com a OpenAI fica em `http://localhost:8080/v1`.

| Pasta | Tamanho | Quando usar |
|---|--:|---|
| `mlx-6bit/` | 7,0 GB | **Recomendado.** Testado num Mac M4 de 16 GB: sondagem geral 18/18 (3 rodadas) e comportamentos novos 45/45 |
| `mlx-8bit/` | 8,9 GB | Mais fiel e mais pesado (não medido) |
| `mlx-4bit/` | 5,6 GB | Economiza memória; na v8.1, o 4 bits errou mais a escolha de ferramenta que o 6 bits (não medido na v9) |

O MLX inclui a visão (imagens). Também dá para usar o GGUF no Mac com o llama.cpp ou o Ollama ([llama-cpp.md](llama-cpp.md), [ollama.md](ollama.md)).
