Fonte do vídeo animado do Reel 2. Para gerar de novo:
1. Dentro desta pasta: npm pack @fontsource/dm-serif-display @fontsource/eb-garamond, extraia cada pacote em fonts/<nome-do-pacote>/ (ex.: fonts/fontsource-dm-serif-display-5.3.1/package/...)
2. node render.js video ../reel2-culpa-de-descansar.mp4   (precisa de Playwright e ffmpeg)
   node render.js stills 2 10 22   gera quadros soltos em stills/

Versão B (só texto): DIR=fonte-b node render.js video ../reel2b-culpa-de-descansar-texto.mp4
Versão C (tela dividida, inspire marcado): DIR=fonte-c node render.js video ../reel2c-tela-dividida.mp4
