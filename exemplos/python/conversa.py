"""Conversa simples com o BRaia pela API compatível com a OpenAI.

Uso:
    pip install openai
    python conversa.py

Variáveis de ambiente (opcionais):
    BRAIA_URL    endereço da API (padrão: http://localhost:8080/v1, o llama.cpp)
                 Ollama: http://localhost:11434/v1 · LM Studio: http://localhost:1234/v1
    BRAIA_MODELO nome do modelo (padrão: braia-4b; no Ollama: braia-startup/braia:4b-v9)
    BRAIA_CHAVE  chave da API, se o servidor pedir (padrão: sem-chave)
"""
import os
from datetime import datetime

from openai import OpenAI

cliente = OpenAI(
    base_url=os.environ.get("BRAIA_URL", "http://localhost:8080/v1"),
    api_key=os.environ.get("BRAIA_CHAVE", "sem-chave"),
)
MODELO = os.environ.get("BRAIA_MODELO", "braia-4b")

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
agora = datetime.now()

# A data e a hora no prompt fazem o cumprimento e o "abre hoje/amanhã" saírem certos.
sistema = (
    "Você é BRaia, assistente virtual da Doce Sabor (confeitaria, Fortaleza-CE).\n"
    f"Canal: whatsapp. Data/hora: {agora:%Y-%m-%d %H:%M} ({DIAS[agora.weekday()]}). "
    "Atendimento: segunda a sábado, 8h às 18h.\n\n"
    "# REGRAS\n"
    "- Encomenda de bolo só com 2 dias de antecedência.\n"
    "- Não temos preços neste canal: para valores, passe para a equipe."
)

historico = [{"role": "system", "content": sistema}]
print("Converse com o BRaia (Ctrl+C para sair).\n")
while True:
    try:
        texto = input("Você: ").strip()
    except (KeyboardInterrupt, EOFError):
        print()
        break
    if not texto:
        continue
    historico.append({"role": "user", "content": texto})
    resposta = cliente.chat.completions.create(model=MODELO, messages=historico, temperature=0.7)
    fala = resposta.choices[0].message.content or ""
    historico.append({"role": "assistant", "content": fala})
    print(f"BRaia: {fala}\n")
