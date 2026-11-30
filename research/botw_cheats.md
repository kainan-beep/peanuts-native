# BOTW 1.8.2 no Peanuts: cheats e mods de save

Build: TID 01007EF00011E000, BID DE0B6AC4EFC1DDA7 (update v1048576).

## Durabilidade infinita (adaptada)

Origem: lista do Gamerjin para a 1.8.2 (banwe1/Switch1-cheats, "№6. 装备耐久不减").
A original põe a caverna em 0x208DBD0. No Peanuts esse endereço cai no subsdk0, e o host recusa a escrita
("code, read-only data, key page or patch area of module subsdk0"). Sem a caverna, o desvio em 0xA81F14
pula para lixo, e o resultado é tela preta.

Correção: mesma lógica, com a caverna no padding de zeros do fim do texto do main (o texto acaba em 0x148D964
e o rodata começa em 0x148E000):

    [Durabilidade infinita]
    04000000 0148D970 B9400669   ldr  w9, [x19, #4]
    04000000 0148D974 3100053F   cmn  w9, #1
    04000000 0148D978 B9401FA9   ldr  w9, [x29, #0x1c]   (instrução original)
    04000000 0148D97C 1A8903E9   csel w9, wzr, w9, eq
    04000000 0148D980 17D7D166   b    0xA81F18
    04000000 00A81F14 14282E97   b    0x148D970           (desvio, escrito por último)

Restaurar: `04000000 00A81F14 B9401FA9`.
Teste no S25 (2026-11-30): as 6 palavras foram escritas no main, nenhuma recusada, e o jogo rodou.

Instalação (pasta files do app dev.nxnative.android.botw):
- `mods-manual/cheats/DE0B6AC4EFC1DDA7.txt`
- no `env-01007EF00011E000.txt`: `DM_CHEATS=<pasta>` e `DM_CHEATS_ON=Durabilidade infinita`
- `DM_CHEATS_DEBUG=1` só para diagnóstico: escreve o log na tela do jogo
- backup do env sem cheat: `env-01007EF00011E000.txt.bak-cheat`

Para reancorar: `scripts/cheat_anchor.py` precisa de `lz4` e `capstone` (venv) e do main NSO. O main sai do .nup
sem copiar o arquivo inteiro: um arquivo esparso local com header + TOC, mais o extent do main buscado com
`adb exec-out dd`. O `import` não consegue reancorar uma caverna fora do main ("outside the main NSO image").
Nesse caso, mova a caverna para o padding do texto à mão, como acima.

## Mods de save (research/botw_save.py)
`show <sav>` mostra o resumo e `arrows <in> <out> [N]` põe N flechas. Os 6 slots estão com 30 corações,
stamina 3000, 999999 rupias, flechas ~999 e armas editadas com durabilidade alta.
