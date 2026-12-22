"""Check distributed theme files and report text contrast."""
import json, runpy, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parent
lab=runpy.run_path(str(root/'preview'))
colors=lab['colors']
for app in ['alacritty','helix']:
    expected=subprocess.check_output([sys.executable,str(root/'preview'),'--print',app])
    assert expected.rstrip()+b'\n'==(root/'themes'/f'{app}.toml').read_bytes(), app
c=colors('Tidemark')
assert json.loads((root/'palette.json').read_text())=={k:'#'+v for k,v in c.items()}
def luminance(h):
    def linear(x):
        return ((x+.055)/1.055)**2.4 if x>.04045 else x/12.92
    return sum(w*linear(v/255) for w,v in zip((.2126,.7152,.0722),bytes.fromhex(h)))
for name in lab['names']:
    p=colors(name)
    for page in range(3):
        for line in lab['content'](name,page,60):
            lab['paint'](line,p,60)
    for front,back in [('fg','bg'),('comment','bg'),('comment','sel'),('kw','sel')]:
        ratio=(luminance(p[front])+.05)/(luminance(p[back])+.05)
        print(f'{name:10} {front:8} on {back:3} {ratio:.2f}')
        if name=='Tidemark':
            assert ratio>=4.5
            assert f'{ratio:.2f}∶1' in (root/'README.md').read_text()
