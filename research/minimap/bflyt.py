# BFLYT: lista painéis (nome, tipo, posição, tamanho) e permite mudar a translação de um painel no lugar
import struct
PANES={b'pan1',b'pic1',b'txt1',b'wnd1',b'bnd1',b'prt1',b'scr1',b'ali1'}
def sections(b):
    assert b[:4]==b'FLYT'; hs,=struct.unpack_from('<H',b,0x6); n,=struct.unpack_from('<H',b,0x10); off=hs
    for _ in range(n):
        mg=b[off:off+4]; sz,=struct.unpack_from('<I',b,off+4); yield mg,off,sz; off+=sz
def panes(b):
    depth=0; out=[]
    for mg,off,sz in sections(b):
        if mg==b'pas1': depth+=1
        elif mg==b'pae1': depth-=1
        elif mg in PANES:
            name=b[off+0xC:off+0xC+24].split(b'\0')[0].decode()
            tx,ty,tz,rx,ry,rz,sx,sy,w,h=struct.unpack_from('<10f',b,off+0x2C)
            out.append(dict(kind=mg.decode(),name=name,depth=depth,off=off,t=(tx,ty),s=(sx,sy),size=(w,h)))
    return out
def set_translate(b, off, x, y):
    b=bytearray(b); struct.pack_into('<2f',b,off+0x2C,x,y); return bytes(b)
