#!/usr/bin/env bash
# Conversa de uma mensagem com o BRaia pela API compatível com a OpenAI.
# Uso: ./conversa.sh "boa tarde, vcs abrem amanhã?"
# Variáveis: BRAIA_URL (padrão http://localhost:8080/v1), BRAIA_MODELO (padrão braia-4b), BRAIA_CHAVE.
set -euo pipefail

URL="${BRAIA_URL:-http://localhost:8080/v1}"
MODELO="${BRAIA_MODELO:-braia-4b}"
CHAVE="${BRAIA_CHAVE:-sem-chave}"
PERGUNTA="${1:-boa tarde, vcs abrem amanhã?}"
AGORA="$(date '+%Y-%m-%d %H:%M (%A)')"

# Monta o JSON com Python para não quebrar acentos e aspas.
CORPO="$(python3 - "$MODELO" "$AGORA" "$PERGUNTA" <<'PY'
import json, sys
modelo, agora, pergunta = sys.argv[1:4]
print(json.dumps({
    "model": modelo,
    "messages": [
        {"role": "system", "content": f"Você é BRaia, assistente virtual da Loja Exemplo. Data/hora: {agora}. "
                                      "Atendimento: segunda a sábado, 9h às 18h."},
        {"role": "user", "content": pergunta},
    ],
}, ensure_ascii=False))
PY
)"

# O JSON vai pela entrada padrão (--data-binary @-): evita problema de acento no argumento em alguns terminais.
printf '%s' "$CORPO" | curl -s "$URL/chat/completions" \
  -H "Content-Type: application/json; charset=utf-8" \
  -H "Authorization: Bearer $CHAVE" \
  --data-binary @- | python3 -c "import json,sys; print(json.load(sys.stdin)['choices'][0]['message']['content'])"
