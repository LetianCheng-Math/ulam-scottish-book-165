"""Generate the vector diagram, typeset the note and add page furniture."""
from pathlib import Path
from io import BytesIO
import subprocess
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent
TMP = HERE / 'tmp' / 'pdfs'
OUT = HERE / 'output' / 'pdf'
TMP.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

def figure():
    canvas = Canvas(str(HERE / 'crossing.pdf'), pagesize=(440, 116))
    teal, ink, red = map(HexColor, ['#125B61', '#16343C', '#A94920'])
    canvas.setFillColor(HexColor('#F1F6F5'))
    canvas.roundRect(0, 0, 440, 116, 5, fill=1, stroke=0)
    canvas.setStrokeColor(HexColor('#BFD1CF'))
    canvas.line(220, 14, 220, 103)
    for i, x in enumerate((58, 278)):
        y, r = 52, 32
        canvas.setFillColor(ink)
        canvas.setFont('Helvetica-Bold', 8.6)
        canvas.drawString(x-r, 97, ['INPUT', 'IMAGE'][i])
        canvas.setFont('Helvetica', 8.8)
        canvas.drawString(x-r+40, 97, ['Segment outside the square', 'Path crossing the boundary'][i])
        canvas.setStrokeColor(teal)
        canvas.setLineWidth(.65)
        canvas.rect(x-r, y-r, 2*r, 2*r, fill=0)
        canvas.setFillColor(teal)
        for j in range(8):
            a = -r+j*r/4
            for dx,dy in ((a,-r),(r,a),(-a,r),(-r,-a)):
                canvas.circle(x+dx,y+dy,1.36,fill=1,stroke=0)
        pts = [(2+j/7,0) for j in range(8)] if not i else [(0,0),(.42,.53),(.87,.37),(1.26,.44),(1.62,-.16),(2.18,-.39),(2.48,.02),(3,0)]
        canvas.setStrokeColor(red)
        canvas.setFillColor(red)
        canvas.setLineWidth(1.3)
        for j,(u,v) in enumerate(pts):
            if j:
                a,b=pts[j-1]
                canvas.line(x+a*r,y+b*r,x+u*r,y+v*r)
            canvas.circle(x+u*r,y+v*r,2.1 if j in (0,len(pts)-1) else 1.45,fill=1,stroke=0)
        canvas.setFont('Helvetica-Bold',9)
        canvas.drawCentredString(x+pts[0][0]*r,y-13,'0' if i else '2e')
        canvas.drawCentredString(x+3*r,y-13,'3e')
        canvas.setFillColor(teal)
        canvas.setFont('Helvetica',8)
        canvas.drawCentredString(x,6,'fixed grid')
    canvas.showPage()
    canvas.save()

def build():
    figure()
    for _ in range(2):
        cmd=['pdflatex','-interaction=nonstopmode','-halt-on-error',
             '-output-directory='+str(TMP),'-jobname=paper',
             r'\def\decorated{yes}\input{paper.tex}']
        result=subprocess.run(cmd,cwd=HERE,capture_output=True)
        if result.returncode:
            print(result.stdout.decode(errors='replace')[-1050:])
            result.check_returncode()
    log=(TMP/'paper.log').read_text(encoding='utf8',errors='replace')
    print('\n'.join(x for x in log.splitlines() if 'Warning' in x or 'Overfull' in x or 'Output written' in x))
    reader=PdfReader(TMP/'paper.pdf')
    writer=PdfWriter(clone_from=reader)
    for i,p in enumerate(writer.pages):
        w,h=map(float,(p.mediabox.width,p.mediabox.height))
        buf=BytesIO()
        c=Canvas(buf,pagesize=(w,h))
        c.setFillColor(HexColor('#16555A'))
        c.setFont('Helvetica-Bold',8.2)
        c.drawString(74,h-43,'THE SCOTTISH BOOK     /     165')
        c.setFont('Helvetica',9)
        c.drawRightString(w-74,h-43,'Greedy bi-Lipschitz extension')
        c.setStrokeColor(HexColor('#A9BCBF'))
        c.setLineWidth(.45)
        c.line(74,h-53,w-74,h-53)
        c.drawCentredString(w/2,38,f'{i+1}    /    {len(writer.pages)}')
        c.showPage()
        c.save()
        buf.seek(0)
        p.merge_page(PdfReader(buf).pages[0])
    writer.write(OUT/'Ulam165.pdf')

if __name__=='__main__':
    build()
