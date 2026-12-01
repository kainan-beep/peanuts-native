# Mod de sombra do BOTW 1.8.2: em Pack/Bootup_Graphics.pack → System/KSys/U-King.Nin_NX_NVN.release.ssarc → gsys.bgmsconf (AAMP),
# o inteiro em 0xfb0 é o depth_shadow_tex_width/height do objeto Main (só esses dois parâmetros apontam para ele; 680 no original).
# Uso: python3 mkshadow.py <Bootup_Graphics.pack original> <saida.pack> <novo valor>
import struct, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'minimap')); import sarc, yaz0
src, dst, val = sys.argv[1], sys.argv[2], int(sys.argv[3])
pack = open(src, 'rb').read()
d0, = struct.unpack_from('<I', pack, 0xC); nn, = struct.unpack_from('<H', pack, 0x1A)
names = [n for n, _ in sarc.parse(pack)[1]]
ent = [list(struct.unpack_from('<IIII', pack, 0x20 + 16 * i)) for i in range(nn)]
ci = names.index('System/KSys/U-King.Nin_NX_NVN.release.ssarc'); comp = pack[d0 + ent[ci][2]:d0 + ent[ci][3]]
dec = bytearray(yaz0.decompress(comp))
cd0, = struct.unpack_from('<I', dec, 0xC); cn = [n for n, _ in sarc.parse(bytes(dec))[1]]
gi = cn.index('gsys.bgmsconf'); h, a, s, en = struct.unpack_from('<IIII', dec, 0x20 + 16 * gi); g = cd0 + s
assert dec[g:g + 4] == b'AAMP'
old, = struct.unpack_from('<i', dec, g + 0xfb0); assert old == 680, old
struct.pack_into('<i', dec, g + 0xfb0, val)
align, = struct.unpack_from('>I', comp, 8)
nc = yaz0.compress_literal(bytes(dec), align); assert yaz0.decompress(nc) == bytes(dec)
order = sorted(range(nn), key=lambda j: ent[j][2]); pos = 0; data = bytearray()
for j in order:
    off = d0 + ent[j][2]; al = min(off & -off, 0x2000) if off else 0x2000
    blob = nc if j == ci else pack[d0 + ent[j][2]:d0 + ent[j][3]]
    while (d0 + pos) % al: data.append(0); pos += 1
    s0 = pos; data += blob; pos += len(blob); ent[j][2], ent[j][3] = s0, pos
head = bytearray(pack[:d0])
for j in range(nn): struct.pack_into('<IIII', head, 0x20 + 16 * j, *ent[j])
newp = bytearray(bytes(head) + bytes(data)); struct.pack_into('<I', newp, 8, len(newp))
f1, f2 = dict(sarc.parse(pack)[1]), dict(sarc.parse(bytes(newp))[1])
assert all(f1[k] == f2[k] for k in f1 if k != names[ci])
os.makedirs(os.path.dirname(dst) or '.', exist_ok=True); open(dst, 'wb').write(newp)
print('sombra %d -> %d; pack %d -> %d bytes' % (old, val, len(pack), len(newp)))
