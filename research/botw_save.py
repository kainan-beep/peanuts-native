#!/usr/bin/env python3
"""Leitor/editor mínimo do game_data.sav do Zelda: Breath of the Wild (Switch, little-endian).

Formato: um cabeçalho de 0x0C bytes e depois pares de 8 bytes (hash CRC32 do nome da flag, valor u32). Arrays repetem o mesmo hash,
um par por elemento; strings de 64 bytes (string64, como PorchItem) ocupam 16 pares seguidos de 4 bytes de texto cada.
Uso:
  botw_save.py show <arquivo.sav>                     resumo: corações, stamina, rupias, inventário com quantidade/durabilidade
  botw_save.py arrows <entrada.sav> <saida.sav> [N]   todas as flechas do inventário com N unidades (padrão 999)
"""
import struct, sys, zlib

HDR = 0x0C

def h(name): return zlib.crc32(name.encode()) & 0xffffffff

def load(path):
    data = bytearray(open(path, 'rb').read())
    n = (len(data) - HDR) // 8
    return data, n

def entries(data, n, name):
    """Os índices (posição de cada par) do flag name, na ordem do arquivo."""
    k = h(name); out = []
    for i in range(n):
        if struct.unpack_from('<I', data, HDR + 8 * i)[0] == k: out.append(i)
    return out

def val(data, i): return struct.unpack_from('<I', data, HDR + 8 * i + 4)[0]
def fval(data, i): return struct.unpack_from('<f', data, HDR + 8 * i + 4)[0]
def setval(data, i, v): struct.pack_into('<I', data, HDR + 8 * i + 4, v)

def strings64(data, idx):
    """PorchItem: 16 pares de 4 bytes por string."""
    out = []
    for s in range(0, len(idx) - 15, 16):
        b = b''.join(struct.pack('<I', val(data, idx[s + j])) for j in range(16))
        out.append(b.split(b'\0', 1)[0].decode('ascii', 'replace'))
    return out

def summary(path):
    data, n = load(path)
    def one(name, f=False):
        e = entries(data, n, name)
        return (fval(data, e[0]) if f else val(data, e[0])) if e else None
    hearts = one('MaxHartValue'); stam = one('StaminaMax', True); rup = one('CurrentRupee')
    print('corações: %s (%s quartos) | stamina máx: %s | rupias: %s' % (hearts / 4 if hearts else None, hearts, stam, rup))
    items = strings64(data, entries(data, n, 'PorchItem')); v1 = entries(data, n, 'PorchItem_Value1')
    used = [(i, it, val(data, v1[i])) for i, it in enumerate(items) if it]
    arrows = [(i, it, q) for i, it, q in used if it.endswith('Arrow') or 'Arrow_' in it]
    weapons = [(i, it, q) for i, it, q in used if it.startswith(('Weapon_',))]
    print('itens no inventário: %d | armas: %d (durabilidade: %s) | flechas: %s' % (
        len(used), len(weapons), sorted({q for _, _, q in weapons})[:6], [(it, q) for _, it, q in arrows]))
    return data, n, items, v1, arrows

def set_arrows(src, dst, count):
    data, n, items, v1, arrows = summary(src)
    for i, it, q in arrows: setval(data, v1[i], count)
    open(dst, 'wb').write(data)
    print('-> %d tipos de flecha com %d unidades em %s' % (len(arrows), count, dst))

if __name__ == '__main__':
    if sys.argv[1] == 'show': summary(sys.argv[2])
    elif sys.argv[1] == 'arrows': set_arrows(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 999)
