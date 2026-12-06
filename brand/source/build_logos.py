# FWUI brand v5 generator (Bahnschrift). Usage: python3 brand/source/build_logos.py brand/source/fonts/bahnschrift.ttf brand/logos/svg
# Bahnschrift is a Windows-supplied Microsoft font. Glyphs are converted to outlines here;
# the font file itself must never be committed or served on the web.
import sys, os, math, io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
FONT, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
CHAR="#1C1A19"; BRICK="#B23A26"; LIME="#EFE7DA"; MORTAR="#8C8279"; WHITE="#FFFFFF"
BLOB=open(FONT,"rb").read()
_inst={}
def inst(wght,wdth=100):
    k=(wght,wdth)
    if k not in _inst:
        f=TTFont(io.BytesIO(BLOB)); _inst[k]=instancer.instantiateVariableFont(f,{"wght":wght,"wdth":wdth})
    return _inst[k]
UPM=2048; CAP=1454/UPM

def text(txt,size,wght,wdth=100,track=0.0):
    """Shaped (kerned) text -> (svg path d, advance width). track in em."""
    face=hb.Face(BLOB); font=hb.Font(face); font.set_variations({"wght":wght,"wdth":wdth})
    buf=hb.Buffer(); buf.add_str(txt); buf.guess_segment_properties(); hb.shape(font,buf,{"kern":True})
    tt=inst(wght,wdth); gs=tt.getGlyphSet(); order=tt.getGlyphOrder(); s=size/UPM
    pen=SVGPathPen(gs); bp=BoundsPen(gs); x=0.0; n=len(buf.glyph_infos)
    for i,(info,pos) in enumerate(zip(buf.glyph_infos,buf.glyph_positions)):
        m=(s,0,0,-s,x+pos.x_offset*s,-pos.y_offset*s); g=gs[order[info.codepoint]]
        g.draw(TransformPen(pen,m)); g.draw(TransformPen(bp,m))
        x+=pos.x_advance*s + (track*size if i<n-1 else 0)
    TEXT_INK[0]=(bp.bounds[0],bp.bounds[2])
    return pen.getCommands(), x
TEXT_INK=[None]
def ink(txt,size,wght,track=0.0):
    """returns (d, x0, x1) where x0/x1 are ink edges"""
    d,_=text(txt,size,wght,100,track); return (d,)+TEXT_INK[0]

# ---- Fort Worth skyline, simplified for small sizes: clean silhouettes, one gap width, no slits or ticks.
B=[ ("Courthouse",34,180,"dome"),("AT&T",16,300,"spire"),("Omni",24,447,"stepped"),
    ("Burnett Plaza",30,567,"flat"),("BofA Tower",22,547,"crown"),("777 Main",22,525,"crown"),
    ("Fort Worth Tower",20,488,"flat"),("Wells Fargo",22,477,"notch"),("Frost",20,369,"slant"),("Deco 969",16,315,"flat")]
def skyline(width,height,gap,only=None):
    BB=[b for b in B if (only is None or b[0] in only)]
    tw=sum(b[1] for b in BB); avail=width-gap*(len(BB)-1); kx=avail/tw; ky=height/max(b[2] for b in BB)
    d=[]; x=0
    for name,w,hft,kind in BB:
        W=w*kx; H=hft*ky; y=-H
        if kind=="flat": d.append(f"M{x:.2f} 0V{y:.2f}H{x+W:.2f}V0Z")
        elif kind=="spire":
            body=H*.66; d.append(f"M{x:.2f} 0V{-body:.2f}H{x+W*.5-W*.14:.2f}L{x+W*.5:.2f} {y:.2f}L{x+W*.5+W*.14:.2f} {-body:.2f}H{x+W:.2f}V0Z")
        elif kind=="stepped":
            s=H*.05; d.append(f"M{x:.2f} 0V{y+s:.2f}H{x+W*.2:.2f}V{y:.2f}H{x+W*.8:.2f}V{y+s:.2f}H{x+W:.2f}V0Z")
        elif kind=="crown":
            s=H*.07; d.append(f"M{x:.2f} 0V{y+s:.2f}L{x+W*.5:.2f} {y:.2f}L{x+W:.2f} {y+s:.2f}V0Z")
        elif kind=="notch":
            s=H*.06; d.append(f"M{x:.2f} 0V{y:.2f}H{x+W*.36:.2f}V{y+s:.2f}H{x+W*.64:.2f}V{y:.2f}H{x+W:.2f}V0Z")
        elif kind=="slant": d.append(f"M{x:.2f} 0V{y+H*.1:.2f}L{x+W:.2f} {y:.2f}V0Z")
        elif kind=="dome":
            hb_=H*.5; r=W*.3
            d.append(f"M{x:.2f} 0V{-hb_:.2f}H{x+W*.5-r:.2f}A{r:.2f} {r:.2f} 0 0 1 {x+W*.5+r:.2f} {-hb_:.2f}H{x+W:.2f}V0Z")
        x+=W+gap
    return " ".join(d)

def svg(vb,body,label): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">{body}</svg>\n'

# ---------- PRIMARY (stacked) WORDMARK ----------
# Everything aligns to the ink edges of FORT WORTH: rule, subtitle. One rule weight, one gap.
S=100; capH=CAP*S
fw_d,fx0,fx1=ink("FORT WORTH",S,700,0.02); FW=fx1-fx0
RULE=capH*0.07; GAP=capH*0.2
SKY_H=capH*1.25; SKY_W=FW*0.68
sky=skyline(SKY_W,SKY_H,gap=SKY_W*0.014)
SUB_T=0.45  # subtitle tracking in em
_,k=text("UAS INSTITUTE",1,600,100,0)
def sub_fit(target,t):
    size=target/(k+12*t)
    for _ in range(4):  # refine against ink width
        d,x0,x1=ink("UAS INSTITUTE",size,600,t); size*=target/(x1-x0)
    return (size,)+ink("UAS INSTITUTE",size,600,t)
sub_size,sub_d,sx0,sx1=sub_fit(FW,SUB_T); subcap=CAP*sub_size
def wordmark(fg,accent,sub):
    y_rule=-capH-GAP-RULE; top=y_rule-SKY_H; y_sub=GAP*1.25+subcap
    body=(f'<path d="{sky}" fill="{fg}" transform="translate({fx0+(FW-SKY_W)/2:.2f} {y_rule:.2f})"/>'
          f'<rect x="{fx0:.2f}" y="{y_rule:.2f}" width="{FW:.2f}" height="{RULE:.2f}" fill="{accent}"/>'
          f'<path d="{fw_d}" fill="{fg}"/>'
          f'<path d="{sub_d}" fill="{sub}" transform="translate({fx0-sx0:.2f} {y_sub:.2f})"/>')
    pad=capH*0.25
    return svg(f"{fx0-pad:.2f} {top-pad:.2f} {FW+2*pad:.2f} {y_sub-top+2*pad:.2f}",body,"Fort Worth UAS Institute")
for name,fg,acc,sub in [("wordmark-primary",CHAR,BRICK,BRICK),("wordmark-reversed",WHITE,BRICK,"#D9604B"),
                        ("wordmark-black","#000","#000","#000"),("wordmark-white",WHITE,WHITE,WHITE)]:
    open(f"{OUT}/{name}.svg","w").write(wordmark(fg,acc,sub))

# ---------- HORIZONTAL LOCKUP (site header, tight spaces) ----------
# Skyline mark spans the text block height: rule bottom = subtitle baseline.
def horizontal(fg,accent,sub):
    T=60; c1=CAP*T
    t1,a0,a1=ink("FORT WORTH",T,700,0.02); W1=a1-a0
    _,k2=text("UAS INSTITUTE",1,600,100,0)
    size2=W1/(k2+12*0.3)
    for _ in range(4):
        t2,b0,b1=ink("UAS INSTITUTE",size2,600,0.3); size2*=W1/(b1-b0)
    t2,b0,b1=ink("UAS INSTITUTE",size2,600,0.3); c2=CAP*size2
    g=c1*0.3; H=c1+g+c2; r=c1*0.08
    mw=H*1.9; sk=skyline(mw,H-r,gap=mw*0.02,only=["Courthouse","AT&T","Omni","Burnett Plaza","BofA Tower","777 Main","Wells Fargo","Frost"])
    tx=mw+c1*0.55
    body=(f'<path d="{sk}" fill="{fg}" transform="translate(0 {H-r:.2f})"/>'
          f'<rect x="0" y="{H-r:.2f}" width="{mw:.2f}" height="{r:.2f}" fill="{accent}"/>'
          f'<path d="{t1}" fill="{fg}" transform="translate({tx-a0:.2f} {c1:.2f})"/>'
          f'<path d="{t2}" fill="{sub}" transform="translate({tx-b0:.2f} {H:.2f})"/>')
    p=c1*0.2
    return svg(f"{-p:.2f} {-p:.2f} {tx+W1+2*p:.2f} {H+2*p:.2f}",body,"Fort Worth UAS Institute")
open(f"{OUT}/wordmark-horizontal.svg","w").write(horizontal(CHAR,BRICK,BRICK))
open(f"{OUT}/wordmark-horizontal-reversed.svg","w").write(horizontal(WHITE,BRICK,"#D9604B"))

# ---------- ICON / FAVICON ----------
sk=skyline(84,56,gap=84*0.05,only=["Courthouse","Omni","Burnett Plaza","BofA Tower","Wells Fargo","Frost"])
icon=(f'<rect width="120" height="120" rx="24" fill="{CHAR}"/>'
      f'<path d="{sk}" fill="{LIME}" transform="translate(18 86)"/>'
      f'<rect x="18" y="86" width="84" height="6" fill="{BRICK}"/>')
open(f"{OUT}/icon.svg","w").write(svg("0 0 120 120",icon,"Fort Worth UAS Institute"))

# ---------- HERO SKYLINE (site banner) ----------
hk=skyline(720,200,gap=720*0.009)
hero=(f'<path d="{hk}" fill="{LIME}" fill-opacity=".92" transform="translate(340 292)"/>'
      f'<rect x="0" y="292" width="1400" height="8" fill="{BRICK}"/>')
open(f"{OUT}/hero-skyline.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{hero}</svg>\n')

# ---------- BADGE (secondary mark; not used on the website) ----------
def arc_text(txt,radius,center_ang,size,wght,fill,bottom=False):
    tt=inst(wght); gs=tt.getGlyphSet(); cmap=tt.getBestCmap(); sc=size/UPM; out=[]
    widths=[gs[cmap[ord(c)]].width*sc if c!=' ' else size*0.32 for c in txt]
    sp=size*0.14; total=sum(widths)+sp*(len(txt)-1); sgn=-1 if bottom else 1
    a=center_ang-sgn*total/radius/2
    for c,w in zip(txt,widths):
        if c!=' ':
            mid=a+sgn*(w/2)/radius; px,py=radius*math.cos(mid),radius*math.sin(mid)
            rot=math.degrees(mid)+(90 if not bottom else -90)
            pen=SVGPathPen(gs); gs[cmap[ord(c)]].draw(TransformPen(pen,(sc,0,0,-sc,-w/2,0)))
            yoff=0 if not bottom else CAP*size
            out.append(f'<path d="{pen.getCommands()}" transform="translate({px:.2f} {py:.2f}) rotate({rot:.2f}) translate(0 {yoff:.2f})" fill="{fill}"/>')
        a+=sgn*(w+sp)/radius
    return "".join(out)
def badge(bg,fg,acc,muted):
    R=200; p=[f'<circle r="{R}" fill="{bg}"/>',f'<circle r="{R-9}" fill="none" stroke="{acc}" stroke-width="6"/>',
              f'<circle r="{R-60}" fill="none" stroke="{muted}" stroke-width="2.5"/>']
    p.append(arc_text("FORT WORTH UAS INSTITUTE",R-46,-math.pi/2,24,700,fg))
    p.append(arc_text("SAFETY · EDUCATION · RESEARCH",R-46,math.pi/2,19,600,fg,bottom=True))
    for sx in (-1,1): p.append(f'<circle cx="{sx*(R-35)}" cy="0" r="5" fill="{acc}"/>')
    tw=200; sk=skyline(tw,96,gap=tw*0.018); base=34
    p.append(f'<path d="{sk}" fill="{fg}" transform="translate({-tw/2} {base})"/>')
    p.append(f'<rect x="{-tw/2}" y="{base}" width="{tw}" height="5" fill="{acc}"/>')
    d,x0,x1=ink("EST. 2026 · TEXAS",17,600,0.12)
    p.append(f'<path d="{d}" fill="{muted}" transform="translate({-(x0+x1)/2:.2f} {base+38})"/>')
    return svg("-204 -204 408 408","".join(p),"Fort Worth UAS Institute badge")
open(f"{OUT}/badge-primary.svg","w").write(badge(CHAR,LIME,BRICK,MORTAR))
open(f"{OUT}/badge-light.svg","w").write(badge(LIME,CHAR,BRICK,MORTAR))
print('built',OUT)
