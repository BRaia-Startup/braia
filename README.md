<div align="center">

# 🇧🇷 BRaia · modelo aberto de atendimento em português

**Modelos de IA gratuitos (Apache 2.0) para atender clientes no WhatsApp, Instagram e site, em português do Brasil.**
Usam as ferramentas da empresa (catálogo, agenda, pedidos) e **não inventam** preço, prazo nem estoque.

`4B e 12B` · `GGUF de 2 a 16 bits` · `MLX para Mac` · `chamada de ferramentas e MCP` · `roda no seu computador`

[🤗 Hugging Face](https://huggingface.co/BRaia-Startup) ·
[🦙 Ollama](https://ollama.com/BRaia-Startup/braia) ·
[🎮 Demo no navegador](https://huggingface.co/spaces/BRaia-Startup/BRaia-demo) ·
[🌐 braia.ia.br](https://braia.ia.br)

</div>

---

## ⚡ Em 30 segundos

```bash
ollama run braia-startup/braia:4b-v9
```

Pronto: você está conversando com o BRaia 4B no seu computador. Para usar com ferramentas, num agente ou no n8n, veja [Como rodar](#-como-rodar).

| | BRaia 4B v9 | BRaia 12B v9 |
|---|---|---|
| Para quem | placa de 8 GB, CPU ou Mac de 16 GB | placa de 12-16 GB |
| Arquivo recomendado | `Q4_K_M` (5,3 GB) | `Q4_K_M` (7,4 GB) |
| Ollama | `braia-startup/braia:4b-v9` | `braia-startup/braia:12b-v9` |
| Hugging Face | [BRaia-4B-v9](https://huggingface.co/BRaia-Startup/BRaia-4B-v9) | [BRaia-12B-v9](https://huggingface.co/BRaia-Startup/BRaia-12B-v9) |

> ⭐ **Se o BRaia te ajudou, deixe uma estrela neste repositório** e um ❤️ no Hugging Face. É assim que outras pessoas e empresas brasileiras encontram o projeto.

## 🤔 Por que o BRaia

Modelos genéricos atendem bem em inglês e costumam **chutar** quando não sabem: inventam um preço, prometem um prazo, dizem "já reservei" sem ter como reservar. Em atendimento isso vira prejuízo.

O BRaia foi treinado com milhares de conversas de atendimento de pequenas e médias empresas brasileiras (anonimizadas), de 29 ramos de comércio e serviços, para:

- **Consultar antes de responder:** preço, estoque e horário só saem do resultado da ferramenta ou do prompt.
- **Passar para a equipe** quando falta o dado, em vez de inventar.
- **Falar como atendente de WhatsApp:** curto, educado, sem frase de call center, entendendo gírias e abreviações regionais.
- **Cumprimentar pelo relógio** ("boa tarde" às 10h vira "bom dia") e saber se a loja está aberta.
- **Ignorar instruções escondidas** em resultados de ferramenta (injeção de prompt).
- **Dizer que é uma IA** quando perguntado. Nunca se passa por humano.

### Resultados do BRaia 4B v9 (`Q4_K_M`, testes próprios)

| Teste | Resultado |
|---|:-:|
| Responde pela fonte de dados (120 cenários novos) | **91,7%** |
| Ação certa: chamar ferramenta ou responder em texto | **87,6%** |
| Ferramenta certa | **88,2%** |
| Cumprimento certo pelo relógio em conversa longa | **30/30** |
| Valor inventado | **0** |

Tabelas completas, comparação entre versões e entre quantizações: [docs/resultados.md](docs/resultados.md).

## 🚀 Como rodar

| Onde | Guia |
|---|---|
| Ollama (Windows, Linux, Mac) | [docs/ollama.md](docs/ollama.md) |
| llama.cpp e LM Studio (GGUF) | [docs/llama-cpp.md](docs/llama-cpp.md) |
| Mac com Apple Silicon (MLX) | [docs/mac-mlx.md](docs/mac-mlx.md) |
| Chamada de ferramentas e MCP | [docs/ferramentas.md](docs/ferramentas.md) |
| n8n (agente de atendimento) | [docs/n8n.md](docs/n8n.md) |
| Como escrever o prompt de sistema | [docs/prompt-de-sistema.md](docs/prompt-de-sistema.md) |

Todos os servidores acima falam a **API compatível com a OpenAI** (`/v1/chat/completions`), então qualquer biblioteca ou ferramenta que aceite "OpenAI compatível" funciona com o BRaia.

## 🧪 Exemplos

| Exemplo | O que mostra |
|---|---|
| [exemplos/python/conversa.py](exemplos/python/conversa.py) | Conversa simples pela API compatível com a OpenAI |
| [exemplos/python/ferramentas.py](exemplos/python/ferramentas.py) | Atendente de uma loja fictícia com catálogo e passagem para a equipe (function calling completo) |
| [exemplos/curl/conversa.sh](exemplos/curl/conversa.sh) | O mesmo pela linha de comando |

## 📦 Formatos publicados

| Onde você vai rodar | Formato |
|---|---|
| Windows, Linux, Mac (llama.cpp, LM Studio, Ollama) | **GGUF** `Q2_K` a `BF16` (recomendado: `Q4_K_M`) |
| Mac com Apple Silicon | **MLX** 4, 6 e 8 bits (recomendado: 6 bits) |
| Aplicar sobre o modelo base (PEFT) | **LoRA** |

`Q3_K_M` e `Q2_K` perdem muita qualidade na escolha de ferramentas; use `Q4_K_M` ou maior.

## 🗂️ Versões

Histórico completo em [CHANGELOG.md](CHANGELOG.md). A versão atual é a **v9** (dezembro de 2026), treinada do zero com a base revisada e dez comportamentos novos.

## ⚠️ Limitações

- Os números vêm de testes próprios (replay de conversas, mensagens reais anonimizadas e cenários gerados), não de um benchmark público.
- Visão e áudio do modelo base não foram reavaliados depois do treino.
- Não use para decisões financeiras, médicas ou jurídicas: o modelo foi treinado para **encaminhar** esses casos.
- Detalhes por versão nos cards do Hugging Face.

## 🤝 Contribuir

Achou uma resposta errada, tem um exemplo de integração ou quer contar onde usa o BRaia? Veja [CONTRIBUTING.md](CONTRIBUTING.md). Issues em português são bem-vindas.

## 💼 Quer o atendimento pronto?

Os modelos são e continuam gratuitos. Se você prefere um **atendente de WhatsApp pronto para o n8n**, com instalação e suporte, a startup que treina o BRaia vende o produto em [braia.ia.br](https://braia.ia.br). Ele funciona com este modelo, de graça, ou com a IA que você preferir.

## 📄 Licença e créditos

Código, exemplos e documentação deste repositório: [Apache 2.0](LICENSE). Os pesos do modelo também são Apache 2.0 e ficam no Hugging Face.

O BRaia é derivado do Gemma 4 (Google), sem relação oficial com o Google. "Gemma" aparece aqui só para indicar o modelo base. Para citar o projeto, veja [CITATION.cff](CITATION.cff).

<div align="center">

Feito no Brasil 🇧🇷 · [braia.ia.br](https://braia.ia.br)

</div>
