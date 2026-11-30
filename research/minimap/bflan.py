# BFLAN: lista curvas de animação de painel (FLPA: TX,TY,TZ,RX,RY,RZ,SX,SY,W,H) e permite reescrever valores de chaves
import struct
TGT=['TX','TY','TZ','RX','RY','RZ','SX','SY','W','H']
def sections(b):
    hs,=struct.unpack_from('<H',b,6); n,=struct.unpack_from('<H',b,0x10); off=hs
    for _ in range(n):
        mg=b[off:off+4]; sz,=struct.unpack_from('<I',b,off+4); yield mg,off,sz; off+=sz
def curves(b):
    out=[]
    for mg,off,sz in sections(b):
        if mg!=b'pai1': continue
        frames,loop,_,ntex,nent,eoff=struct.unpack_from('<HBBHHI',b,off+8)
        texoff=off+0x14
        for i in range(nent):
            eo=off+struct.unpack_from('<I',b,off+eoff+4*i)[0]
            name=b[eo:eo+28].split(b'\0')[0].decode(); ntag,ismat=b[eo+28],b[eo+29]
            for t in range(ntag):
                to=eo+struct.unpack_from('<I',b,eo+32+4*t)[0]; tm=b[to:to+4]; ne=b[to+4]
                for k in range(ne):
                    ko=to+struct.unpack_from('<I',b,to+8+4*k)[0]
                    idx,tgt,dt=b[ko],b[ko+1],b[ko+2]; nk,=struct.unpack_from('<H',b,ko+4); kof,=struct.unpack_from('<I',b,ko+8)
                    keys=[]; base=ko+kof
                    for j in range(nk):
                        if dt==2: f,v,s=struct.unpack_from('<3f',b,base+12*j); keys.append((f,v,s,base+12*j+4))
                        else: f,v=struct.unpack_from('<fH',b,base+8*j); keys.append((f,v,None,None))
                    out.append(dict(pane=name,tag=tm.decode(),target=(TGT[tgt] if tm==b'FLPA' and tgt<10 else tgt),dtype=dt,keys=keys))
    return out
