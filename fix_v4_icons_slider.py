from pathlib import Path
from datetime import datetime
from urllib.parse import quote
import ast
import shutil

ROOT = Path(__file__).resolve().parent
P = ROOT / 'app.py'
MARK = '/* V4.1 ICON AND SLIDER FIX */'
PATHS = [
'M3 10 L12 3 L21 10 V21 H15 V14 H9 V21 H3 Z',
'M4 18 L10 6 L19 15 M4 18 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 M10 6 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0 M19 15 m-2 0 a2 2 0 1 0 4 0 a2 2 0 1 0 -4 0',
'M4 7 H20 L16 3 M20 17 H4 L8 21 M20 7 L16 11 M4 17 L8 13',
'M3 3 V21 H22 M7 17 V12 M12 17 V8 M17 17 V4',
'M9 3 H15 M10 3 V10 L4 19 Q3 21 6 21 H18 Q21 21 20 19 L14 10 V3 M7 15 H17'
]
CSS = MARK + '''
[data-testid="stSidebar"] [data-testid="stSlider"] {color:#F5D5AE!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] * {color:#F5D5AE!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"],
[data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stSliderThumb"] {background-color:#E3C39B!important;border:2px solid #FFF5E7!important;box-shadow:0 0 0 3px #E3C39B33!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] div:has(> [role="slider"]) {color:#F5D5AE!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] > div > div {background:#A98B83!important;}
[data-testid="stSidebar"] [data-testid="stSlider"] [data-baseweb="slider"] > div > div > div:first-child:not([role="slider"]) {background:#E3C39B!important;}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"], [data-testid="stSidebar"] [data-testid="stCaptionContainer"] * {color:#F1DDE3!important;opacity:1!important;}
.tsp-objective {box-sizing:border-box;min-height:200px!important;height:200px!important;}
.tsp-objective svg {width:32px!important;height:32px!important;stroke-linecap:round;stroke-linejoin:round;}
[data-testid="stTabs"] [role="tab"] {display:flex!important;align-items:center!important;gap:8px!important;}
[data-testid="stTabs"] [role="tab"]::before {content:"";display:inline-block;width:19px;height:19px;flex:0 0 19px;background:#802F45;mask-size:contain;mask-repeat:no-repeat;mask-position:center;-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;}
[data-testid="stTabs"] [role="tab"][aria-selected="true"]::before {background:#FFFFFF;}
'''
for i,path in enumerate(PATHS,1):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="black" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{path}"/></svg>'
    url='url(data:image/svg+xml,'+quote(svg,safe='')+')'
    CSS+=f'[data-testid="stTabs"] [role="tab"]:nth-of-type({i})::before {{mask-image:{url};-webkit-mask-image:{url};}}\n'

def main():
    old=P.read_text(encoding='utf-8-sig')
    if MARK in old:
        print('V4.1 already applied.'); return
    if 'FINAL UI V4' not in old: raise SystemExit('V4 not found. No files changed.')
    new=old
    for a,b in [('⌂ Overview','Overview'),('◇ Visualizer','Visualizer'),('ϟ Comparison','Comparison'),('▥ Performance','Performance'),('◈ Experiment Lab','Experiment Lab')]:
        if a not in new: raise SystemExit('Expected V4 tab not found: '+a+'; no files changed.')
        new=new.replace('"'+a+'"','"'+b+'"')
    for a,b in zip(['M3 18 L8 5 L16 15 L21 4','M4 6 H20 M4 12 H15 M4 18 H18','M3 20 H21 M5 17 V12 M11 17 V7 M17 17 V3'],[PATHS[1],PATHS[2],PATHS[3]]):
        new=new.replace(a,b)
    new=new.replace('</style>',CSS+'\n</style>',1)
    ast.parse(new,filename='app.py')
    backup=ROOT/('theme_backup_v4_1_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    backup.mkdir(); shutil.copy2(P,backup/P.name)
    try: P.write_text(new,encoding='utf-8')
    except Exception:
        shutil.copy2(backup/P.name,P); raise
    print('V4.1 applied. Backup:',backup.name)
    print('Restart Streamlit. Only app.py changed.')
if __name__=='__main__': main()
