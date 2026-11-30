# IA do Negócio: produção automática de vídeos

Canal faceless do Léo (Leonardo Mendes) para pequenos empresários brasileiros.
Instagram/TikTok: @ia.donegocio · YouTube: @iadonegocio.

## Linha editorial
- Público: dono de pequeno negócio no Brasil. Português do Brasil, tom leve e direto.
- O que funciona melhor (métricas de nov/2026): curiosidade / "como funciona?" / "mito ou verdade?"
  sobre tecnologia do dia a dia (Google Maps, Pix, Uber, celular), com uma lição prática
  e gratuita para o negócio no final. Notícias com número chocante no gancho também furam a bolha.
- Evitar: temas que dão medo de usar IA; posts que são só "copia esse prompt".
- Estrutura do roteiro (60–80 s, ~180–220 palavras): pergunta-gancho → "comenta antes do final"
  → explicação → "Segue o i-á do Negócio pra ver o final" → virada → lição pro negócio → "Comenta aqui".
- Escrever "i-á" no lugar de "IA" no texto de narração (o tools/tts.py também converte sozinho).
- Todo fato precisa de fonte verificável; citar fontes na legenda/descrição quando couber.

## Narração (ElevenLabs)
- Voz: Lendário - Cheerful, Vibrant and Fun · voice_id `4za2kOXGgUd57HRSQ1fn` (modelo v4).
- A chave está como segredo de rede no ambiente na nuvem "IA do Negócio" (host api.elevenlabs.io,
  cabeçalho xi-api-key). Nunca colocar a chave em arquivo, log ou mensagem.
- Teste: `python3 tools/tts.py check` · Gerar: `python3 tools/tts.py say roteiro.txt voz.mp3`.

## Vídeo
- 1080x1920, 30 fps, estilo 3D "Modo Curioso": fundo #151a30, destaque lime #c6f432, amarelo #ffe14d,
  laranja #ff5b1f; fontes Archivo 800, Instrument Sans, IBM Plex Mono.
- Legenda karaokê (até 5 palavras, palavra atual em branco), chips de capítulo, carimbos, cards,
  efeitos sonoros discretos (whoosh/pop/thump) e capa 1080x1920.
- Motor de renderização: a construir em `tools/` (three.js + Playwright + ffmpeg).

## Publicação (Metricool, marca 7885158, fuso America/Sao_Paulo)
- Mídia: subir vídeo e capa (.jpg) neste repositório em `AAAA-MM/` e usar o link
  raw.githubusercontent.com no Metricool.
- Instagram REEL + TikTok no melhor horário (getBestTimeToPostByNetwork); YouTube como Short.
- Sempre `autoPublish: false` (o Léo aprova com um toque no app do Metricool), a não ser que ele
  autorize publicação automática.
