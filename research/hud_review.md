# Revisão da HUD de toque (BOTW, S25 Edge, 2026-11-30)

Captura: tela de título, 2340x1080. Paisagem com o tema "tabuleta" das molduras de pedra, bronze e ciano (diff ainda sem commit em
TouchControls.java + btn_frame_ring/btn_frame_stick/btn_bg_stone).

## Geral
1. Os ícones instalados são traço cinza-escuro sobre a pedra escura e quase somem; no céu claro, viram silhueta.
   O preview (botw_icons_preview.png) usava branco quente (#F2EBD3): voltar ao branco quente, com contorno escuro fino.
2. O selo da letra é cinza translúcido e grande (0.40 r): no Y, cobre ~1/4 do botão e parte do desenho. Fazer o selo
   opaco branco quente com letra escura e reduzir para ~0.30 r, deslocado para fora do aro (0.80 r).
3. A moldura tem anel duplo, arcos ciano e marcas de bronze. Nos botões pequenos (R, ZL, L, −, +), fica poluída e
   rouba área do ícone. Abaixo de ~30 dp de raio: um só aro fino com 4 marcas, sem os arcos internos.
4. Os arcos ciano já aparecem em repouso, então não dá para distinguir o aperto. Em repouso, deixar só bronze/branco;
   o ciano entra apenas ao apertar (como diz o comentário do tema).

## Ícone a ícone
- Y ataque (espada): boa leitura; o selo cobre a ponta da lâmina (ver item 2).
- A ação (mão): ok.
- X pular (figura de braços abertos): parece queda livre ou estrela. Trocar por figura saltando com seta para cima
  (o "^ + base" do preview era mais claro).
- B correr (figura correndo): ok, mas os traços são finos e o desenho é pequeno. Engrossar o traço.
- ZR arco: arco com flecha parece um escudo com seta. Confunde com o ZL ao lado (os dois são redondos e da mesma cor).
  Usar o arco de perfil, mais aberto, como no preview.
- ZL escudo: ok isolado. Encosta na borda direita e cobre o texto do menu do jogo.
- R arremessar: um rabisco curvo, ilegível. Usar a mão com a arma e uma seta curva (como o "throw" do preview).
- L runa (Tablet Sheikah com +): ok. Disputa o canto com a etiqueta de versão "peanuts-native-0.1.9-dev".
- − mapa: ok.  + inventário (mochila): ok.
- Botão ○ do topo (mostrar/ocultar): pequeno, sem tema e quase invisível no céu claro. Dar a mesma pedra com moldura mínima.
- D-pad: cinza chapado, o único elemento sem tema. Aplicar pedra e bronze, com setas em branco quente.
- Analógico: a moldura grande é boa. O painel de FPS invade o aro de baixo: subir o analógico ~24 dp ou reduzir o painel.

## Layout
- O leque direito (Y/X/B/A/ZR/ZL) ocupa ~1/3 da largura e cobre o menu do título e os textos do lado direito do jogo.
  Em gameplay, o HUD do BOTW à direita (minimapa, temperatura e barulho) fica no topo, então dá para baixar ZR/ZL ~20 dp.
- A etiqueta de versão no canto superior esquerdo poderia sumir depois de alguns segundos.
