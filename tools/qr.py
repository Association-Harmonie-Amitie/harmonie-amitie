# QR codes (SVG for the site, PNG for print) - needs: pip install segno
# Usage from repo root: python3 -I tools/qr.py
import os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import segno
from generate import FORM, url, LANGS, RDV_ANCHOR
ROOT=os.path.dirname(HERE); OUT=os.path.join(ROOT,'img','qr'); os.makedirs(OUT,exist_ok=True)
NAVY='#14284b'
def targets(l): return {'join':FORM[l], 'rdv':url(l,'rendez-vous')+'?utm_source=qr&utm_campaign=rdv-2026-12'}
for l in LANGS:
    for k,u in targets(l).items():
        q=segno.make(u,error='m')
        q.save(os.path.join(OUT,f'{k}-{l}.svg'),scale=4,border=2,dark=NAVY,light='#ffffff',xmldecl=False,svgns=True,title=u)
        if len(sys.argv)>1: q.save(os.path.join(sys.argv[1],f'qr-{k}-{l}.png'),scale=20,border=3,dark=NAVY)
        print(k,l,u)
