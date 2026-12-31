# disk(out, pixfiles) : data disk = DR Draw working disk plus the named .PIX files
import os, subprocess, glob
W = os.path.expanduser('~/work/cpc-dr-draw')
def disk(out, pix):
    B = W + '/base'
    if not os.path.isdir(B):
        os.makedirs(B)
        subprocess.run(['python3', '-B', '-I', W + '/tools/cpcdsk.py', W + '/draw.dsk', 'get', B], check=True, stdout=subprocess.DEVNULL)
    keep = [B + '/' + f for f in sorted(os.listdir(B)) if f != 'DRMSG80.TXT']
    subprocess.run(['python3', '-B', '-I', W + '/tools/put.py', W + '/draw.dsk', W + '/' + out] + keep + list(pix), check=True, stdout=subprocess.DEVNULL)
