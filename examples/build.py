from pathlib import Path
import runpy, tempfile, subprocess
import pymupdf as pdf
root=Path(__file__).resolve().parent
lab=runpy.run_path(str(root.parent/'preview'))
colors=lab['colors']
def lum(h):
    def linear(x):
        x/=255
        return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    return sum(w*linear(x) for w,x in zip((.2126,.7152,.0722),bytes.fromhex(h)))
template=r'''\definecolor{ground}{HTML}{@bg}\definecolor{ink}{HTML}{@fg}
\definecolor{selection}{HTML}{@sel}\definecolor{note}{HTML}{@note}
\pagecolor{ground}\color{ink}
\vspace*{16pt}\hspace*{19pt}\begin{minipage}[t]{302pt}
{\sffamily\bfseries\large\strut @name}\hfill{\footnotesize\ttfamily @ratio:1}\par
\vspace{7pt}\hrule height .36pt\vspace{10pt}
Imagine $N$ metal beads arranged in a ring. At each step, every bead keeps half its heat and gives a quarter to each neighbor. If bead $j$ starts at temperature $f_j$, its temperature after $t$ steps is
\begin{equation*}
 u_j^{(t)}=\sum_{k=0}^{N-1}
 \underbrace{\left(\frac{1}{N}\sum_{\ell=0}^{N-1}
 f_{\ell}\,e^{-2\pi i k\ell/N}\right)}_{\widehat f_k}
 \cos^{2t}\!\left(\frac{\pi k}{N}\right)
 e^{2\pi i k j/N}.
\end{equation*}
\setlength{\fboxsep}{1pt}\colorbox{selection}{The term $k=0$ preserves the mean temperature.} For even $N$, the alternating pattern of hot and cold beads disappears in a single step, since $\cos(\pi/2)=0$.
\par\vspace{8pt}{\small\itshape\color{note}Check: for $N=8$, the mode $k=4$ vanishes at $t=1$.}
\end{minipage}\par\newpage
'''
tiles=[]
names=('Mist','Tidemark','Soft','Tide')
for name in names:
    c=colors(name)
    bg,fg=c['bg'],c['fg']
    ratio=(lum(fg)+.05)/(lum(bg)+.05)
    tiles.append(template.replace('@sel',c['sel']).replace('@note',c['comment']).replace('@name',name).replace('@ratio',f'{ratio:.2f}').replace('@bg',bg).replace('@fg',fg))
with tempfile.TemporaryDirectory() as d:
    Path(d,'colors.tex').write_text(tiles[0]+''.join(tiles))
    subprocess.run(['pdflatex','-halt-on-error','-interaction=batchmode',str(root/'tile.tex')],cwd=d,check=True)
    print([l for l in Path(d,'tile.log').read_text().splitlines() if 'Overfull' in l])
    src=pdf.open(Path(d,'tile.pdf'))
    assert len(src)==5
    doc=pdf.open()
    w,h=src[0].rect.width,src[0].rect.height
    page=doc.new_page(width=2*w,height=2*h)
    for i in range(4):
        x,y=i%2*w,i//2*h
        page.show_pdf_page(pdf.Rect(x,y,x+w,y+h),src,i+1)
    import re
    page=doc.new_page(width=2*w,height=2*h)
    for key,style in [('jet','Regular'),('slant','Italic'),('heavy','Bold')]:
        page.insert_font(fontname=key,fontfile=subprocess.check_output(['fc-match','-f','%{file}','JetBrains Mono:style='+style],text=True))
    def rgb(k):
        return tuple(v/255 for v in bytes.fromhex(c[k]))
    for i,name in enumerate(names):
        c=colors(name)
        x,y=i%2*w,i//2*h
        page.draw_rect((x,y,x+w,y+h),color=None,fill=rgb('bg'))
        page.insert_text((x+18,y+24),name,fontname='heavy',fontsize=12,color=rgb('fg'))
        page.insert_text((x+w-120,y+23),'#'+c['fg']+' on #'+c['bg'],fontname='jet',fontsize=8.5,color=rgb('fg'))
        lines=lab['content'](name,1,49)[:9]+['']+lab['content'](name,0,49)[9:15]
        for j,line in enumerate(lines):
            top=y+34+j*12.6
            left=x+18
            fg,bg,font='fg','bg','jet'
            for token in re.split(r'(\{[a-z!:/]+\})',line):
                if re.fullmatch(r'\{[a-z!:/]+\}',token):
                    label=token[1:-1]
                    if label=='/':label='fg'
                    fg,_,bg=label.partition(':')
                    bg=bg or 'bg'
                    font='heavy' if fg.startswith('!') else ('slant' if fg=='comment' else 'jet')
                    fg=fg.lstrip('!')
                    continue
                token=token[:round((x+w-18-left)/6)]
                if not token:continue
                end=left+6*len(token)
                if bg!='bg':page.draw_rect((left,top,end,top+12.6),color=None,fill=rgb(bg))
                page.insert_text((left,top+9.9),token,fontname=font,fontsize=10,color=rgb(fg))
                left=end
    doc.set_metadata({'title':'Tidemark • Reading and programming'})
    doc.set_toc([[1,'Heat on a ring',1],[1,'Helix and terminal',2]])
    doc.subset_fonts()
    doc.save(root/'compare.pdf',garbage=4,deflate=True)
    for num,name in enumerate(('math','code'),1):
        subprocess.run(['pdftoppm','-f',str(num),'-l',str(num),'-r','288','-singlefile','-png',str(root/'compare.pdf'),str(root/name)],check=True)
    # Pair the two Tidemark quadrants for the README at the same scale.
    banner=pdf.open()
    strip=banner.new_page(width=2*w,height=h)
    for i in range(2):
        strip.show_pdf_page(pdf.Rect(i*w,0,(i+1)*w,h),doc,i,clip=pdf.Rect(w,0,2*w,h))
    banner.save(Path(d,'strip.pdf'))
    subprocess.run(['pdftoppm','-r','216','-singlefile','-png',str(Path(d,'strip.pdf')),str(root/'tidemark')],check=True)
