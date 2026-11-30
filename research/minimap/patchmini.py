# Sobe o minimapa do BOTW: em anim/AppMap_00_MiniMap.bflan, TY de N_Cut_00/N_Cut_01 no quadro final vai de -240 para +Y (canto de cima à direita).
# Edita o stream Yaz0 de Layout/Common.sblarc só onde precisa (quebrando as cópias que cobrem os bytes alvo) e remonta o Bootup.pack mantendo os alinhamentos.
import struct, sys, sarc, bflan, yaz0
NEW_Y = float(sys.argv[1]) if len(sys.argv) > 1 else 240.0
pack = open('Bootup.pack','rb').read()
d0, = struct.unpack_from('<I', pack, 0xC); nn, = struct.unpack_from('<H', pack, 0x1A)
names = [n for n,_ in sarc.parse(pack)[1]]
ent = [list(struct.unpack_from('<IIII', pack, 0x20+16*i)) for i in range(nn)]
ci = names.index('Layout/Common.sblarc'); comp = pack[d0+ent[ci][2]:d0+ent[ci][3]]
dec = yaz0.decompress(comp)
# alvos no arquivo descompactado
cd0, = struct.unpack_from('<I', dec, 0xC); cn = [n for n,_ in sarc.parse(dec)[1]]
ai = cn.index('anim/AppMap_00_MiniMap.bflan'); h,a,s,en = struct.unpack_from('<IIII', dec, 0x20+16*ai); aoff = cd0+s
want = bytearray(dec); targets = []
def fset(off, val):
    struct.pack_into('<f', want, off, val); targets.extend(range(off, off+4))
def fileoff(name):
    j = cn.index(name); hh,aa,ss,ee = struct.unpack_from('<IIII', dec, 0x20+16*j); return cd0+ss, cd0+ee
# 1) minimapa: TY final de N_Cut_00/N_Cut_01 -240 -> NEW_Y
for c in bflan.curves(dec[aoff:cd0+en]):
    if c['pane'] in ('N_Cut_00','N_Cut_01') and c['target']=='TY':
        for f,v,sl,vo in c['keys']:
            if f >= 1 and abs(v+240) < 0.01: fset(aoff+vo, NEW_Y)
# 2) indicadores ao lado do mapa sobem o mesmo tanto (layout e animações do MainScreen)
SHIFT = NEW_Y + 240; GAUGES = ('Pa_Sensor_00','Pa_SoundGauge_00','Pa_TempMeter_00','Pa_Time_00','Pa_Weather_00')
lo, hi = fileoff('blyt/MainScreen_00.bflyt'); import bflyt
for p in bflyt.panes(dec[lo:hi]):
    if p['name'] in GAUGES: fset(lo + p['off'] + 0x30, p['t'][1] + SHIFT)
for n in cn:
    if n.startswith('anim/MainScreen_00'):
        lo, hi = fileoff(n)
        for c in bflan.curves(dec[lo:hi]):
            if c['pane'] in GAUGES and c['tag']=='FLPA' and c['target']=='TY':
                for f,v,sl,vo in c['keys']: fset(lo+vo, v + SHIFT)
assert targets, 'curvas não encontradas'
# ops do stream
size, = struct.unpack_from('>I', comp, 4); align = comp[8:12]; ops = []; i = 16; out = 0
while out < size:
    code = comp[i]; i += 1
    for bit in range(8):
        if out >= size: break
        if code & (0x80>>bit): ops.append(('L', comp[i])); i += 1; out += 1
        else:
            b1,b2 = comp[i],comp[i+1]; i += 2; n = b1>>4; dist = ((b1&0xf)<<8|b2)+1
            if n == 0: n = comp[i]+0x12; i += 1
            else: n += 2
            ops.append(('C', dist, n)); out += n
def rebuild(ops, bad):
    res = []; o = 0
    for op in ops:
        if op[0]=='L': res.append(('L', want[o]) if o in bad else op); o += 1; continue
        _, dist, n = op
        if not any(o <= t < o+n for t in bad): res.append(op); o += n; continue
        k = 0
        while k < n:   # partes sem alvo continuam cópia (>=3), o resto vira literal
            if o+k in bad: res.append(('L', want[o+k])); k += 1; continue
            m = k
            while m < n and o+m not in bad: m += 1
            if m-k >= 3:
                while m-k > 0:
                    step = min(m-k, 273); 
                    if m-k-step in (1,2): step = m-k-3 if m-k-3 >= 3 else step
                    res.append(('C', dist, step)); k += step
                    if m-k in (1,2): 
                        for q in range(k, m): res.append(('L', want[o+q]))
                        k = m
            else:
                for q in range(k, m): res.append(('L', want[o+q]))
                k = m
        o += n
    return res
def emit(ops):
    outb = bytearray(b'Yaz0' + struct.pack('>I', size) + align + bytes(4))
    for g in range(0, len(ops), 8):
        grp = ops[g:g+8]; code = 0; body = bytearray()
        for j, op in enumerate(grp):
            if op[0]=='L': code |= 0x80>>j; body.append(op[1])
            else:
                _, dist, n = op; dd = dist-1
                if n < 0x12: body += bytes([((n-2)<<4)|(dd>>8), dd&0xff])
                else: body += bytes([dd>>8, dd&0xff, n-0x12])
        outb.append(code); outb += body
    return bytes(outb)
bad = set(targets)
for it in range(20):
    nc = emit(rebuild(ops, bad)); nd = yaz0.decompress(nc)
    diff = {k for k in range(len(want)) if nd[k] != want[k]}
    if not diff: break
    bad |= diff
assert nd == bytes(want), 'descompactado não bate'
print('Common.sblarc', len(comp), '->', len(nc), 'bytes; posições literais', len(bad))
# remontar o SARC mantendo alinhamentos (potência de 2 do offset original, até 0x2000)
order = sorted(range(nn), key=lambda j: ent[j][2]); blobs = {}
for j in range(nn): blobs[j] = nc if j == ci else pack[d0+ent[j][2]:d0+ent[j][3]]
pos = 0; data = bytearray()
for j in order:
    off = d0+ent[j][2]; al = min(off & -off, 0x2000) if off else 0x2000
    while (d0+pos) % al: data.append(0); pos += 1
    s0 = pos; data += blobs[j]; pos += len(blobs[j]); ent[j][2], ent[j][3] = s0, pos
head = bytearray(pack[:d0])
for j in range(nn): struct.pack_into('<IIII', head, 0x20+16*j, *ent[j])
newp = bytes(head) + bytes(data); struct.pack_into('<I', bytearray(newp), 8, len(newp))
newp = bytearray(newp); struct.pack_into('<I', newp, 8, len(newp))
open('Bootup.mod.pack','wb').write(newp)
# conferência
e2, fs2 = sarc.parse(bytes(newp)); f2 = dict(fs2); f1 = dict(sarc.parse(pack)[1])
assert all(f2[k] == f1[k] for k in f1 if k != 'Layout/Common.sblarc')
d2 = yaz0.decompress(f2['Layout/Common.sblarc']); a2 = dict(sarc.parse(d2)[1])['anim/AppMap_00_MiniMap.bflan']
for c in bflan.curves(a2):
    if c['pane'].startswith('N_Cut') and c['target'] in ('TX','TY'): print(c['pane'], c['target'], [(f, v) for f,v,_,_ in c['keys']])
cm = dict(sarc.parse(d2)[1])
for p in bflyt.panes(cm['blyt/MainScreen_00.bflyt']):
    if p['name'] in GAUGES: print(p['name'], p['t'])
for c in bflan.curves(cm['anim/MainScreen_00_Dungeon.bflan']):
    if c['pane'] in GAUGES and c['target']=='TY': print('Dungeon', c['pane'], [(f,v) for f,v,_,_ in c['keys']])
print('Bootup.pack', len(pack), '->', len(newp))
