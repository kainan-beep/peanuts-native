# SARC mínimo (little-endian, como no Switch): lista e extrai arquivos; reconstrói com os mesmos nomes/ordem
import struct
def parse(b):
    assert b[:4]==b'SARC'; bom=b[6:8]; e='<' if bom==b'\xff\xfe' else '>'
    hl, = struct.unpack_from(e+'H',b,4); dstart, = struct.unpack_from(e+'I',b,0xC)
    assert b[0x14:0x18]==b'SFAT'; _, nn, hm = struct.unpack_from(e+'HHI',b,0x18)
    nodes=[struct.unpack_from(e+'IIII',b,0x20+16*i) for i in range(nn)]
    t=0x20+16*nn; assert b[t:t+4]==b'SFNT'; names=t+8
    out=[]
    for h,attr,s,en in nodes:
        off=names+(attr&0xffff)*4; name=b[off:b.index(b'\0',off)].decode()
        out.append((name,b[dstart+s:dstart+en]))
    return e,out
