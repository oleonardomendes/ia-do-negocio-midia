#!/usr/bin/env python3
"""Narração do IA do Negócio via API do ElevenLabs.

A chave NÃO fica neste código: o ambiente na nuvem "IA do Negócio" guarda a chave
como segredo de rede e o proxy injeta o cabeçalho `xi-api-key` nas chamadas para
api.elevenlabs.io.

Uso:
  python3 tools/tts.py check                      # testa acesso, mostra a voz e os modelos
  python3 tools/tts.py say roteiro.txt saida.mp3  # gera a narração de um arquivo de texto
  python3 tools/tts.py say - saida.mp3 <<< "texto" # texto pela entrada padrão
Opções: --model ID  (padrão: o v4 encontrado em /v1/models, senão eleven_multilingual_v2)
"""
import json, re, sys, urllib.request

API = "https://api.elevenlabs.io/v1"
VOICE_ID = "4za2kOXGgUd57HRSQ1fn"  # Lendário - Cheerful, Vibrant and Fun

def req(path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(API + path, data=data, method="POST" if data else "GET",
                               headers={"Content-Type": "application/json", "Accept": "*/*"})
    with urllib.request.urlopen(r, timeout=180) as resp:
        return resp.read()

def pick_model():
    try:
        models = json.loads(req("/models"))
        ids = [m["model_id"] for m in models]
        for mid in ids:
            if "v4" in mid and "flash" not in mid and "turbo" not in mid:
                return mid, ids
        return "eleven_multilingual_v2", ids
    except Exception as e:  # sem permissão de leitura de modelos
        return "eleven_multilingual_v2", [f"(não listou modelos: {e})"]

def prep(text):
    # O ElevenLabs lia "IA" como "ai-ei": escrevemos "i-á" (palavra isolada, maiúscula).
    return re.sub(r"\bIA\b", "i-á", text)

def main():
    args = sys.argv[1:]
    model = None
    if "--model" in args:
        i = args.index("--model"); model = args[i + 1]; del args[i:i + 2]
    if not args or args[0] not in ("check", "say"):
        print(__doc__); sys.exit(1)
    if args[0] == "check":
        v = json.loads(req(f"/voices/{VOICE_ID}"))
        print("Voz:", v.get("name"), "|", VOICE_ID)
        m, ids = pick_model(); print("Modelo escolhido:", model or m); print("Modelos:", ", ".join(ids))
        return
    src, out = args[1], args[2]
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    model = model or pick_model()[0]
    audio = req(f"/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128",
                {"text": prep(text.strip()), "model_id": model})
    open(out, "wb").write(audio)
    print(f"OK: {out} ({len(audio)//1024} KB) modelo={model}")

if __name__ == "__main__":
    main()
