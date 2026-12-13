"""Typeset a single uninterrupted portrait. Pillow + fontTools. Run from asset directory."""
from PIL import Image, ImageFont, ImageDraw, ImageCms, ImageOps
from fontTools.ttLib import TTFont
from functools import lru_cache
import sys,json
@lru_cache(None)
def font(name,size,weight):
    f=ImageFont.truetype(name+'.ttf',size)
    axes=TTFont(name+'.ttf')['fvar'].axes
    f.set_variation_by_axes([{'wght':weight,'opsz':48}.get(a.axisTag,a.defaultValue) for a in axes])
    return f

def render(art, spec, out):
    im=Image.open(art).convert('RGB')
    if abs(im.width/im.height-.8)>.015: raise ValueError('Supply one portrait at 4:5')
    im=ImageOps.fit(im,(1080,1350),method=Image.Resampling.LANCZOS)
    d=ImageDraw.Draw(im)
    for block in spec:
        x,y,w,h,size,kind,color,lines=block
        if x<54 or x+w>1026 or y<42 or y+h>1308: raise ValueError('unsafe crop')
        for n in range(size,29,-2):
            f=font('Newsreader' if kind=='title' else 'Archivo',n,740 if kind!='deck' else 540)
            boxes=[f.getbbox(line) for line in lines]
            if max(b[2]-b[0] for b in boxes)<=w and sum(b[3]-b[1] for b in boxes)+(len(lines)-1)*int(n*.14)<=h: break
        else: raise ValueError('Shorten copy')
        if kind=='title' and n<66: raise ValueError('Headline too small')
        for line,b in zip(lines,boxes):
            if color=='paper':
                d.rectangle((x-12,y-9,x+b[2]-b[0]+12,y+b[3]-b[1]+9),fill='#fbf6e9')
            d.text((x-b[0],y-b[1]),line,font=f,fill='#17130e' if color=='paper' else color)
            y+=b[3]-b[1]+int(n*.14)
    im.save(out,quality=95,subsampling=0,icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
if __name__=='__main__': render(sys.argv[1],json.load(open(sys.argv[2])),sys.argv[3])

def excerpt(art, title, passage, article, out, cream=False, focus=.44):
    """Use a verbatim contiguous passage from plain article text."""
    if not 10 <= len(passage.split()) <= 38 or ' '.join(passage.split()) not in ' '.join(article.split()):
        raise ValueError('Check article excerpt')
    paper,ink,wine='#fbf6e9','#17130e','#600c19'
    im=Image.new('RGB',(1080,1350),paper if cream else wine)
    im.paste(ImageOps.fit(Image.open(art).convert('RGB'),(1080,675),method=Image.Resampling.LANCZOS, centering=(.5,focus)))
    d=ImageDraw.Draw(im)
    d.text((67,728),'THE COLLAR UP CLUB    /    FREE TO READ',font=font('Archivo',31,750),fill=wine if cream else paper,anchor='lt')
    def wrap(s,f):
        lines=[]
        for word in s.split():
            if f.getlength(word)>944: raise ValueError('Word exceeds measure')
            if not lines or f.getlength(lines[-1]+' '+word)>944: lines.append(word)
            else: lines[-1]+=' '+word
        return lines
    for size in range(96,65,-2):
        heading=font('Newsreader',size,750)
        lines=wrap(title,heading)
        if len(lines)<=2: break
    else: raise ValueError('Tighten headline')
    y=807
    for line in lines:
        d.text((65,y),line,font=heading,anchor='lt',fill=ink if cream else paper)
        y+=size
    y+=33
    for n in range(52,39,-1):
        body=font('Newsreader',n,440)
        lines=wrap(passage,body)
        if y+len(lines)*int(n*1.19)<=1300: break
    else: raise ValueError('Choose shorter excerpt')
    for line in lines:
        d.text((67,y),line,font=body,anchor='lt',fill=ink if cream else paper)
        y+=int(n*1.19)
    im.save(out,quality=95,subsampling=0,icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes())
