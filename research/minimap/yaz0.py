# Yaz0: descompressão e uma compressão simples (só literais: válido, um pouco maior)
import struct
def decompress(b):
    assert b[:4]==b'Yaz0'; size,=struct.unpack_from('>I',b,4); out=bytearray(); i=16
    while len(out)<size:
        code=b[i]; i+=1
        for bit in range(8):
            if len(out)>=size: break
            if code&(0x80>>bit): out.append(b[i]); i+=1
            else:
                b1,b2=b[i],b[i+1]; i+=2; dist=((b1&0xf)<<8|b2)+1; n=b1>>4
                if n==0: n=b[i]+0x12; i+=1
                else: n+=2
                for _ in range(n): out.append(out[-dist])
    return bytes(out)
def compress_literal(d, align=0):
    out=bytearray(b'Yaz0'+struct.pack('>II',len(d),align)+bytes(4))
    for j in range(0,len(d),8):
        chunk=d[j:j+8]; out.append((0xff00>>len(chunk))&0xff if len(chunk)<8 else 0xff); out+=chunk
    return bytes(out)
