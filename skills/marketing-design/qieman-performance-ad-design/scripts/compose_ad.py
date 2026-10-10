#!/usr/bin/env python3
"""Deterministic logo + text composition; no generative trademarks or fonts."""
import argparse, io, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def wrap(draw, text, font, width):
    result=[]
    for paragraph in text.split('\n'):
        line=''
        for char in paragraph:
            if line and draw.textbbox((0,0),line+char,font=font)[2] > width:
                result.append(line);line=char
            else: line+=char
        result.append(line)
    return result

def main():
    p=argparse.ArgumentParser()
    for a in ('background','logo','font','copy','output'):p.add_argument('--'+a,required=True,type=Path)
    p.add_argument('--theme',choices=['dark','light'],default='dark')
    a=p.parse_args()
    for path in (a.background,a.logo,a.font,a.copy):
        if not path.is_file():p.error('Missing original input file: '+str(path))
    data=json.loads(a.copy.read_text(encoding='utf-8'))
    if any(not isinstance(data.get(k),str) or not data[k] for k in ('headline','subtitle','risk')):p.error('Missing exact text field')
    bg=Image.open(a.background).convert('RGBA');w,h=bg.size
    if 9*w==16*h: target=(1280,720)
    elif 16*w==9*h:target=(720,1280)
    else:p.error('Background ratio not 9:16 or 16:9: cannot crop or stretch')
    image=bg.resize(target,Image.Resampling.LANCZOS);W,H=target;draw=ImageDraw.Draw(image)
    if a.logo.suffix.lower()=='.svg':
        try: import cairosvg
        except ImportError:p.error('cairosvg missing for official SVG')
        mark=Image.open(io.BytesIO(cairosvg.svg2png(url=str(a.logo),output_width=2000))).convert('RGBA')
    else:mark=Image.open(a.logo).convert('RGBA')
    markwidth=int(W*(.48 if H>W else .33)); markheight=round(mark.height*markwidth/mark.width)
    if markheight > H*.10:p.error('Official logo cannot fit top safe zone')
    image.alpha_composite(mark.resize((markwidth,markheight),Image.Resampling.LANCZOS),(int(W*.05),int(H*.04)))
    draw=ImageDraw.Draw(image)
    zones=[(.17,.35,.09,22),(.39,.50,.052,17),(.77,.97,.031,15)] if H>W else [(.18,.43,.10,21),(.45,.59,.054,17),(.66,.96,.032,13)]
    texts=(data['headline'],data['subtitle'],data['risk']+('\n'+data['extra_risk'] if data.get('extra_risk') else ''))
    color='#FFFFFF' if a.theme=='dark' else '#152D5C'
    for i,(text,(start,end,scale,minimum)) in enumerate(zip(texts,zones)):
        width=int(W*.90);available=int(H*(end-start))
        for size in range(int(min(W,H)*scale),minimum-1,-1):
            font=ImageFont.truetype(str(a.font),size);lines=wrap(draw,text,font,width);lineheight=int(size*1.32)
            if len(lines)*lineheight<=available:break
        else:p.error('Text overflows; redesign background/layout instead of deforming or omitting')
        y=int(H*start)
        for line in lines:
            draw.text((int(W*.05),y),line,font=font,fill=color)
            y+=lineheight
    a.output.parent.mkdir(parents=True,exist_ok=True)
    image.convert('RGB').save(a.output,'PNG')
    manifest={'background':str(a.background),'official_logo':str(a.logo),'font_path':str(a.font),'dimensions':target,'exact_copy':data,'status':'rendered; manual visual/legal review required'}
    a.output.with_suffix('.manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
    print('Created:',a.output,'size:',target)

if __name__=='__main__':main()
