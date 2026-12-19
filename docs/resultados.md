# Resultados

Todos os números são de **testes próprios** do BRaia: replay de conversas de atendimento, mensagens reais de clientes (anonimizadas) e cenários gerados que não entraram no treino. Não são um benchmark público. Cada número vem de uma rodada; a variação entre rodadas e entre quantizações é de alguns pontos.

Medidos em **GGUF `Q4_K_M` no llama.cpp**, com o raciocínio (*thinking*) desligado.

## BRaia 4B v9

### Evolução das versões

| Métrica | v7 | v8 | v8.1 | **v9** |
|---|:-:|:-:|:-:|:-:|
| Ação certa (chamar ferramenta × responder em texto) | 86,3 | 86,1 | 87,7 | **87,6** |
| Ferramenta certa | 84,6 | 82,1 | 84,1 | **88,2** |
| Passou para a equipe quando o preço não estava disponível | 58,8 | 47,1 | 58,8 | **76,5** |
| Fonte de dados (120 cenários novos) | 89,2% | — | 85,0% | **91,7%** |
| Cliente cumprimenta errado: segue o relógio | 21/30 | 26/30 | 28/30 | **30/30** |
| Sondagem geral (18 casos × 3) | 38/54 | 46/54 | 51/54 | **54/54** |
| Valor inventado | 0 | 0 | 0 | **0** |

v8.1 e v9 foram medidos no mesmo dia com os mesmos scripts; v7 e v8 vêm das medições da época (servem de referência). Diferenças de 1 a 4 pontos entre versões estão dentro da variação do teste.

### Quantizações

| Métrica | Q2_K | Q3_K_M | **Q4_K_M** | Q6_K | Q8_0 | BF16 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Tamanho | 4,4 GB | 4,9 GB | **5,3 GB** | 6,2 GB | 8,0 GB | 15,1 GB |
| Ação certa | 68,7 | 85,0 | **87,6** | 88,0 | 87,9 | 87,6 |
| Ferramenta certa | 0,0 | 69,7 | **88,2** | 84,1 | 83,6 | 84,1 |
| Fonte de dados | 7,5% | 66,7% | **91,7%** | 86,7% | 87,5% | 88,3% |
| Cumprimento certo pelo relógio | 33% | 95% | **98%** | 100% | 99% | 100% |
| Valor inventado | 0,0 | 0,0 | **0,0** | 0,0 | 0,2 | 0,0 |

`Q4_K_M`, `Q6_K`, `Q8_0` e `BF16` se equivalem (diferenças dentro da variação): use o `Q4_K_M`, que é o menor. `Q3_K_M` já perde na escolha de ferramenta e na fonte de dados. `Q2_K` não serve para atendimento.

No Mac, o `mlx-6bit` do 4B v9 passou 18/18 na sondagem geral (3 rodadas) e 45/45 na sondagem dos comportamentos novos.

## BRaia 12B v9

| Teste | v8.1 | **v9** |
|---|:-:|:-:|
| Fonte de dados (120 casos) | 83,3% | **91,7%** |
| Passou para a equipe quando pediram preço sem fonte | 70,6% | **94,1%** |
| Cumprimento certo pelo relógio | 90% | **93%** |
| Conversas longas com cumprimento errado | 22/30 | **7/30** |
| Sondagem geral (18 × 3) | 51/54 | **53/54** |
| Ação certa | **86,9%** | 86,1% |
| Ferramenta certa | **88,2%** | 81,0% |
| Valor inventado | 0% | 0% |

**Custo, dito com franqueza:** no 12B v9 a escolha da ferramenta certa caiu de 88,2% para 81,0%, mais em reclamação e pós-venda. Só o `Q4_K_M` do 12B foi avaliado.

## Teste com os seus dados

Os testes acima usam conversas de empresas brasileiras, mas não substituem a avaliação com o **seu** prompt e as **suas** ferramentas. Antes de colocar em produção, rode umas dezenas de conversas reais do seu negócio e confira as respostas.

Tabelas completas e a descrição de cada teste: cards do [4B v9](https://huggingface.co/BRaia-Startup/BRaia-4B-v9) e do [12B v9](https://huggingface.co/BRaia-Startup/BRaia-12B-v9).
