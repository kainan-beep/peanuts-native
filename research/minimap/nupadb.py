# Lê um .nup do celular por adb, sob demanda (blocos de 1 MiB em cache), sem copiar o arquivo inteiro
import os, sys, subprocess
sys.path.insert(0, os.path.expanduser('~/Desktop/peanuts-fork/dm/tools'))
import nup
DEV = os.environ.get('ADB_DEV', '192.168.0.139:5555')
REMOTE = '/storage/emulated/0/Download/ZeldaBOTW/The Legend of Zelda Breath of the Wild/The Legend of Zelda Breath of the Wild.nup'
LOCAL = os.path.abspath('botw.nup')   # arquivo esparso do mesmo tamanho: só existe para os.open/stat
SIZE = 16779216703
if not os.path.exists(LOCAL):
    with open(LOCAL, 'wb') as f: f.truncate(SIZE)
BLK = 1 << 20; cache = {}
def fetch(i):
    if i not in cache:
        r = subprocess.run(['adb', '-s', DEV, 'exec-out', f'dd if="{REMOTE}" bs={BLK} skip={i} count=1 2>/dev/null'], capture_output=True, check=True)
        cache[i] = r.stdout
    return cache[i]
def pread(fd, n, off, /):
    out = bytearray(); end = min(off + n, SIZE)
    while off < end:
        i, o = divmod(off, BLK); b = fetch(i)[o:o + (end - off)]
        if not b: break
        out += b; off += len(b)
    return bytes(out)
nup.pread = pread
