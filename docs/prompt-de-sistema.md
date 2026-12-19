# Como escrever o prompt de sistema

O BRaia já sabe atender. O prompt de sistema diz **quem é a empresa** e **qual é a situação agora**. Quanto mais ele disser, melhor a resposta.

## Modelo

```text
Você é BRaia, assistente virtual da Padaria Pão Quente (padaria e confeitaria, Recife-PE).
Canal: whatsapp. Data/hora: 2026-12-10 07:52 (quinta). Atendimento: fechado (abre hoje às 08:30).
Nome do contato: Ana.

# REGRAS
- Encomendas de bolo só com 2 dias de antecedência.
- Preço e estoque: só com o resultado da ferramenta.
- Entrega só nos bairros Boa Viagem, Pina e Imbiribeira.
```

## O que não pode faltar

| Item | Por quê |
|---|---|
| **Data, hora e dia da semana** | É o que faz o cumprimento ("bom dia"/"boa tarde"/"boa noite") e o "abrimos hoje/amanhã" saírem certos |
| **Situação do atendimento** (aberto, fechado, abre às...) | O modelo não manda o cliente vir numa loja fechada |
| **Nome e ramo da empresa, cidade** | Contexto para responder do jeito certo |
| **Nome do contato**, se souber | Personaliza sem inventar nome |
| **Regras do negócio** | Prazos, área de entrega, formas de pagamento, o que não fazer |

## Onde ficam os dados

O modelo **não inventa** preço, estoque nem horário. Esses dados precisam vir de um destes lugares:

- **Ferramentas** (recomendado): catálogo, agenda e pedidos consultados na hora. Veja [ferramentas.md](ferramentas.md).
- **Tabela no prompt**: para catálogos pequenos e estáveis, uma lista com nome e preço no próprio prompt funciona.

Sem ferramenta e sem tabela, o BRaia diz que vai passar para a equipe. Isso é de propósito.

## Dicas

- Escreva as regras em frases curtas, uma por linha.
- Não precisa ensinar a ser educado nem a falar português: isso já vem do treino.
- Atualize a data e a hora a cada mensagem (o seu sistema monta o prompt na hora).
- Raciocínio (*thinking*) desligado: o modelo foi treinado para responder direto.
