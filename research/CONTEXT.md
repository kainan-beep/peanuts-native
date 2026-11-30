# Contexto: BOTW 1.8.2 no Galaxy S25 Edge (Peanuts Native fork, app dev.nxnative.android.botw)
- Aparelho: Snapdragon 8 Elite / Adreno 830, 12 GB, tela 1080x2340, painel 120 Hz adaptativo (com toque contínuo fica em 120 Hz).
- Config atual: console_mode Handheld (720p), stretch ligado, fps cap 60, upscaler sgsr1 (DM_VK_NDSR=4), driver Turnip T30 Mr Purple, LSFG off, FPSLocker plan 1.8.2 aplicado.
- Logs de 3 sessões (uma em research/botw-s25-session3.log): 60 fps frio com GPU 4-6 ms/quadro; com calor o Android entra em thermal status 3, GPU cai de 443 MHz para 160-222 MHz e o jogo cai para 24-35 fps. Samsung segura a GPU em ~443 MHz mesmo sem calor (40-50 fps em campo aberto). Linhas úteis: "[vk] pace up to frame" (GPU busy, thermal, headroom, CPU/GPU MHz), "[nvn] timing", "[vk] fps:".
- Objetivo do usuário: deixar o sistema mais folgado (menos calor/consumo) mantendo a MESMA qualidade visual percebida.
