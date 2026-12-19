"""Atendente de uma loja fictícia com chamada de ferramentas (function calling).

Mostra o ciclo completo: o BRaia pede uma ferramenta, o programa executa e devolve
o resultado, e o modelo responde ao cliente com base nele, sem inventar.

Uso:
    pip install openai
    python ferramentas.py                      # conversa no terminal
    python ferramentas.py "tem vestido preto?" # uma pergunta só

Variáveis de ambiente: as mesmas de conversa.py (BRAIA_URL, BRAIA_MODELO, BRAIA_CHAVE).
"""
import json
import os
import sys
from datetime import datetime

from openai import OpenAI

cliente = OpenAI(
    base_url=os.environ.get("BRAIA_URL", "http://localhost:8080/v1"),
    api_key=os.environ.get("BRAIA_CHAVE", "sem-chave"),
)
MODELO = os.environ.get("BRAIA_MODELO", "braia-4b")

# ---------------------------------------------------------------- "banco de dados" da loja
CATALOGO = [
    {"produto": "Vestido midi floral", "cor": "vermelho", "preco": 189.90, "estoque": 4},
    {"produto": "Vestido midi floral", "cor": "azul", "preco": 189.90, "estoque": 0},
    {"produto": "Vestido longo liso", "cor": "preto", "preco": 229.90, "estoque": 2},
    {"produto": "Sandália rasteira", "cor": "caramelo", "preco": 79.90, "estoque": 5},
]


def buscar_produto(termo: str) -> dict:
    palavras = termo.lower().split()
    achados = [p for p in CATALOGO if all(w in f"{p['produto']} {p['cor']}".lower() for w in palavras)]
    return {"resultados": achados} if achados else {"resultados": [], "aviso": "nenhum produto encontrado"}


def transferir_humano(motivo: str, resumo: str) -> dict:
    # Aqui o seu sistema avisaria a equipe (grupo de WhatsApp, e-mail, painel...).
    print(f"   [equipe avisada] motivo: {motivo} | resumo: {resumo}")
    return {"ok": True}


FUNCOES = {"buscar_produto": buscar_produto, "transferir_humano": transferir_humano}

FERRAMENTAS = [
    {"type": "function", "function": {
        "name": "buscar_produto",
        "description": "Procura produtos no catálogo da loja e devolve preço e estoque",
        "parameters": {"type": "object",
                       "properties": {"termo": {"type": "string", "description": "produto e/ou cor"}},
                       "required": ["termo"]}}},
    {"type": "function", "function": {
        "name": "transferir_humano",
        "description": "Passa a conversa para a equipe da loja",
        "parameters": {"type": "object",
                       "properties": {"motivo": {"type": "string"}, "resumo": {"type": "string"}},
                       "required": ["motivo", "resumo"]}}},
]

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
agora = datetime.now()
SISTEMA = (
    "Você é BRaia, assistente virtual da Loja Flor de Lis (moda feminina, Fortaleza-CE).\n"
    f"Canal: whatsapp. Data/hora: {agora:%Y-%m-%d %H:%M} ({DIAS[agora.weekday()]}). "
    "Atendimento: segunda a sábado, 9h às 18h.\n\n"
    "# REGRAS\n"
    "- Preço e estoque: só com o resultado da ferramenta buscar_produto.\n"
    "- Reserva e troca: passe para a equipe com transferir_humano."
)


def responder(historico: list) -> str:
    """Chama o modelo até ele responder em texto, executando as ferramentas que pedir."""
    for _ in range(5):  # limite de rodadas de ferramenta
        r = cliente.chat.completions.create(model=MODELO, messages=historico, tools=FERRAMENTAS, temperature=0.3)
        msg = r.choices[0].message
        if not msg.tool_calls:
            historico.append({"role": "assistant", "content": msg.content or ""})
            return msg.content or ""
        historico.append({"role": "assistant", "content": msg.content or "",
                          "tool_calls": [c.model_dump() for c in msg.tool_calls]})
        for chamada in msg.tool_calls:
            nome = chamada.function.name
            try:
                args = json.loads(chamada.function.arguments or "{}")
                resultado = FUNCOES[nome](**args) if nome in FUNCOES else {"erro": f"ferramenta {nome} não existe"}
            except Exception as e:  # erro também é resultado: o modelo explica ao cliente
                resultado = {"erro": str(e)}
            print(f"   [ferramenta] {nome}({chamada.function.arguments}) -> {json.dumps(resultado, ensure_ascii=False)}")
            historico.append({"role": "tool", "tool_call_id": chamada.id, "content": json.dumps(resultado, ensure_ascii=False)})
    return "(muitas chamadas de ferramenta seguidas; verifique as ferramentas)"


def main():
    historico = [{"role": "system", "content": SISTEMA}]
    if len(sys.argv) > 1:
        historico.append({"role": "user", "content": " ".join(sys.argv[1:])})
        print(f"BRaia: {responder(historico)}")
        return
    print("Converse com a Loja Flor de Lis (Ctrl+C para sair). Experimente: 'tem vestido azul?', 'quero reservar'.\n")
    while True:
        try:
            texto = input("Você: ").strip()
        except (KeyboardInterrupt, EOFError):
            print()
            break
        if texto:
            historico.append({"role": "user", "content": texto})
            print(f"BRaia: {responder(historico)}\n")


if __name__ == "__main__":
    main()
