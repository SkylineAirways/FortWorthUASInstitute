# FWUI brand v3 generator. Usage: python3 build.py OUTDIR
import sys, os, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
MID="#1C1A19"; ORG="#B23A26"; LIME="#EFE7DA"; STEEL="#8C8279"; WHITE="#FFFFFF"
if os.environ.get("FWUI_PALETTE"):
    import json as _j; _p=_j.loads(os.environ["FWUI_PALETTE"]); MID,ORG,LIME,STEEL=_p["dark"],_p["accent"],_p["light"],_p["muted"]
FD="/usr/share/fonts/opentype/inter/"
F_BLACK=TTFont(FD+"InterDisplay-Black.otf"); F_SEMI=TTFont(FD+"Inter-SemiBold.otf"); F_BOLD=TTFont(FD+"Inter-Bold.otf")

def text_path(font,txt,size,x=0,y=0,track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; s=size/upm
    pen=SVGPathPen(gs); cx=0
    for ch in txt:
        g=cmap.get(ord(ch)); 
        if g is None: continue
        tp=TransformPen(pen,(s,0,0,-s,x+cx,y)); gs[g].draw(tp)
        cx+=gs[g].width*s+track
    return pen.getCommands(), cx-track

def glyph_at(font,ch,size,x,y,rot):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; s=size/upm
    g=cmap[ord(ch)]; w=gs[g].width*s
    pen=SVGPathPen(gs)
    c,sn=math.cos(rot),math.sin(rot)
    # place glyph centered horizontally at (x,y) baseline, rotated by rot
    ox=-w/2
    tp=TransformPen(pen,(s*c, s*sn, s*sn*-1*-1*0+ -(-s)*(-sn) if False else s*sn, -s*c, x+ox*c, y+ox*sn))
    gs[g].draw(tp); return pen.getCommands(), w

# ---- Fort Worth skyline (stylized from real towers, L->R). height in ft -> px via k
def skyline(k=0.1, gap=2.2):
    B=[ # (name, width_units, height_ft, kind)
     ("Courthouse",30,190,"dome"),
     ("AT&T",14,295,"spire"),
     ("Omni",22,447,"stepped"),
     ("Burnett Plaza",30,567,"flat"),
     ("BofA Tower",20,547,"crown"),
     ("777 Main",20,525,"crown"),
     ("Fort Worth Tower",18,488,"slab"),
     ("Wells Fargo",20,477,"notch"),
     ("Frost",18,369,"slant"),
     ("Deco 969",14,315,"flat"),
    ]
    d=[]; x=0
    for name,w,hft,kind in B:
        W=w*k*10; H=hft*k
        y=-H
        if kind=="flat" or kind=="slab":
            d.append(f"M{x:.2f} 0V{y:.2f}H{x+W:.2f}V0Z")
            if kind=="flat" and W>30:
                for f in (.33,.66):
                    xs=x+W*f-0.9; d.append(f"M{xs:.2f} {y+H*.06:.2f}V{-H*.08:.2f}H{xs+1.8:.2f}V{y+H*.06:.2f}Z")
        elif kind=="spire":
            body=H*0.62
            d.append(f"M{x:.2f} 0V{-body:.2f}H{x+W*.2:.2f}V{-body-H*.08:.2f}H{x+W*.8:.2f}V{-body:.2f}H{x+W:.2f}V0Z")
            d.append(f"M{x+W*.42:.2f} {-body-H*.07:.2f}L{x+W*.5:.2f} {y:.2f}L{x+W*.58:.2f} {-body-H*.07:.2f}Z")
        elif kind=="stepped":
            s=H*.05
            d.append(f"M{x:.2f} 0V{y+2*s:.2f}H{x+W*.12:.2f}V{y+s:.2f}H{x+W*.25:.2f}V{y:.2f}H{x+W*.75:.2f}V{y+s:.2f}H{x+W*.88:.2f}V{y+2*s:.2f}H{x+W:.2f}V0Z")
        elif kind=="crown":
            s=H*.045
            d.append(f"M{x:.2f} 0V{y+3*s:.2f}L{x+W*.18:.2f} {y+2*s:.2f}V{y+s:.2f}L{x+W*.5:.2f} {y:.2f}L{x+W*.82:.2f} {y+s:.2f}V{y+2*s:.2f}L{x+W:.2f} {y+3*s:.2f}V0Z")
        elif kind=="notch":
            s=H*.06
            d.append(f"M{x:.2f} 0V{y:.2f}H{x+W*.35:.2f}V{y+s:.2f}H{x+W*.65:.2f}V{y:.2f}H{x+W:.2f}V0Z")
        elif kind=="slant":
            d.append(f"M{x:.2f} 0V{y+H*.12:.2f}L{x+W:.2f} {y:.2f}V0Z")
        elif kind=="dome":
            hb=H*.55; r=W*.28
            d.append(f"M{x:.2f} 0V{-hb:.2f}H{x+W:.2f}V0Z")
            d.append(f"M{x+W*.5-r:.2f} {-hb:.2f}A{r:.2f} {r*1.15:.2f} 0 0 1 {x+W*.5+r:.2f} {-hb:.2f}Z")
            d.append(f"M{x+W*.47:.2f} {-hb-r*1.1:.2f}V{y:.2f}H{x+W*.53:.2f}V{-hb-r*1.1:.2f}Z")
        x+=W+gap
    return " ".join(d), x-gap, max(b[2] for b in B)*k

def quad(cx,cy,r,color,sw):
    a=r*1.15
    return (f'<g stroke="{color}" stroke-width="{sw}" fill="none" stroke-linecap="round">'
      f'<line x1="{cx-a:.2f}" y1="{cy-a:.2f}" x2="{cx+a:.2f}" y2="{cy+a:.2f}"/><line x1="{cx+a:.2f}" y1="{cy-a:.2f}" x2="{cx-a:.2f}" y2="{cy+a:.2f}"/>'
      + "".join(f'<circle cx="{cx+dx*a:.2f}" cy="{cy+dy*a:.2f}" r="{r:.2f}"/>' for dx in(-1,1) for dy in(-1,1)) + '</g>'
      f'<rect x="{cx-r*.55:.2f}" y="{cy-r*.55:.2f}" width="{r*1.1:.2f}" height="{r*1.1:.2f}" rx="{r*.25:.2f}" fill="{color}"/>')

def svg(vb,body,label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">{body}</svg>\n'

# ---------- PRIMARY WORDMARK: skyline rises out of FORT WORTH ----------
def wordmark(fg, accent, sub):
    fw_d, fw_w = text_path(F_BLACK,"FORT WORTH",100,0,0,track=2)
    sky_d, sky_w, sky_h = skyline(k=0.16, gap=2.6)
    # scale skyline to span ~ the "O R T  W O R" middle (60% of word), centered
    target=fw_w*0.62; sc=target/sky_w
    sx=(fw_w-target)/2
    cap=72.7  # Inter Display cap height at 100px ~ 72.7
    sub_d, sub_w = text_path(F_SEMI,"UAS INSTITUTE",30,0,0,track=11)
    subx=(fw_w-sub_w)/2
    top = -cap - sky_h*sc - 6
    body=(f'<g transform="translate(0 {-top:.2f})">'
          f'<path d="{sky_d}" fill="{fg}" fill-rule="evenodd" transform="translate({sx:.2f} {-cap-5:.2f}) scale({sc:.4f})"/>'
          f'<rect x="{sx-14:.2f}" y="{-cap-5:.2f}" width="{target+28:.2f}" height="3" fill="{accent}"/>'
          f'<path d="{fw_d}" fill="{fg}"/>'
          f'<rect x="0" y="22" width="{subx-18:.2f}" height="2.4" fill="{accent}"/>'
          f'<rect x="{subx+sub_w+18:.2f}" y="22" width="{fw_w-(subx+sub_w+18):.2f}" height="2.4" fill="{accent}"/>'
          f'<path d="{sub_d}" fill="{sub}" transform="translate({subx:.2f} 34)"/>'
          '</g>')
    H=-top+60
    return svg(f"-16 -16 {fw_w+32:.1f} {H+24:.1f}", body, "Fort Worth UAS Institute"), fw_w, H

for name,fg,acc,sub in [("wordmark-primary",MID,ORG,ORG),("wordmark-reversed",WHITE,ORG,ORG),("wordmark-black",
    "#000000","#000000","#000000"),("wordmark-white",WHITE,WHITE,WHITE)]:
    s,_,_=wordmark(fg,acc,sub); open(f"{OUT}/{name}.svg","w").write(s)

# ---------- BADGE: aviation patch ----------
def badge(bg, ring, fg, acc):
    R=200; cx=cy=0
    parts=[f'<circle r="{R}" fill="{bg}"/>',
           f'<circle r="{R-8}" fill="none" stroke="{acc}" stroke-width="5"/>',
           f'<circle r="{R-58}" fill="none" stroke="{ring}" stroke-width="2.5"/>']
    # ring text top: FORT WORTH UAS INSTITUTE ; bottom: DRONE PILOT GROUND SCHOOL
    def arc_text(txt,radius,center_ang,size,font,bottom=False,track_deg=None):
        out=[]; gs=font.getGlyphSet(); cmap=font.getBestCmap(); s=size/font['head'].unitsPerEm
        widths=[gs[cmap[ord(c)]].width*s if c!=' ' else size*0.35 for c in txt]
        spacing=size*0.16
        total=sum(widths)+spacing*(len(txt)-1)
        ang_total=total/radius
        a=center_ang-ang_total/2 if not bottom else center_ang+ang_total/2
        for c,w in zip(txt,widths):
            if c==' ':
                a += (w+spacing)/radius*(1 if not bottom else -1); continue
            mid = a + (w/2)/radius*(1 if not bottom else -1)
            px=radius*math.cos(mid); py=radius*math.sin(mid)
            rot=math.degrees(mid)+ (90 if not bottom else -90)
            g=cmap[ord(c)]; pen=SVGPathPen(gs)
            gs[g].draw(TransformPen(pen,(s,0,0,-s,-w/2,0)))
            yoff = 0 if not bottom else size*0.72
            out.append(f'<path d="{pen.getCommands()}" transform="translate({px:.2f} {py:.2f}) rotate({rot:.2f}) translate(0 {yoff:.2f})" fill="{fg}"/>')
            a += (w+spacing)/radius*(1 if not bottom else -1)
        return "".join(out)
    parts.append(arc_text("FORT WORTH UAS INSTITUTE",R-42,-math.pi/2,21,F_BOLD))
    parts.append(arc_text("DRONE PILOT GROUND SCHOOL",R-42,math.pi/2,17,F_SEMI,bottom=True))
    # stars at 9 and 3 o'clock
    def star(x,y,Ro,Ri):
        pts=" ".join(f"{x+(Ro if i%2==0 else Ri)*math.cos(-math.pi/2+i*math.pi/5):.2f},{y+(Ro if i%2==0 else Ri)*math.sin(-math.pi/2+i*math.pi/5):.2f}" for i in range(10))
        return f'<polygon points="{pts}" fill="{acc}"/>'
    parts.append(star(-(R-33),0,9,3.6)); parts.append(star(R-33,0,9,3.6))
    # center: skyline + ground line, drone + flight path kept well inside the inner ring (r=R-58)
    sky_d, sky_w, sky_h = skyline(k=0.16, gap=2.6)
    tw=196; sc=tw/sky_w
    base=40
    parts.append(f'<path d="{sky_d}" fill="{fg}" fill-rule="evenodd" transform="translate({-tw/2:.2f} {base}) scale({sc:.4f})"/>')
    parts.append(f'<rect x="{-tw/2-8:.2f}" y="{base}" width="{tw+16}" height="4" fill="{acc}"/>')
    parts.append(f'<path d="M-88 -42 Q -24 -86 36 -76" fill="none" stroke="{acc}" stroke-width="3.2" stroke-linecap="round" stroke-dasharray="0.1 9"/>')
    parts.append(quad(54,-74,6.5,acc,2.8))
    ttx,tw2=text_path(F_SEMI,"EST. 2026  ·  TEXAS",15,0,0,track=3)
    parts.append(f'<path d="{ttx}" fill="{ring}" transform="translate({-tw2/2:.2f} {base+34})"/>')
    return svg("-204 -204 408 408","".join(parts),"Fort Worth UAS Institute badge")

open(f"{OUT}/badge-primary.svg","w").write(badge(MID,STEEL,LIME,ORG))
open(f"{OUT}/badge-light.svg","w").write(badge(LIME,STEEL,MID,ORG))

# ---------- ICON (avatar / favicon): skyline + ground line in a rounded square ----------
sky_d, sky_w, sky_h = skyline(k=0.16, gap=2.6)
tw=100; sc=tw/sky_w
icon=(f'<rect width="120" height="120" rx="28" fill="{MID}"/>'
      f'<path d="{sky_d}" fill="{LIME}" fill-rule="evenodd" transform="translate({(120-tw)/2:.2f} 88) scale({sc:.4f})"/>'
      f'<rect x="{(120-tw)/2-4:.2f}" y="88" width="{tw+8}" height="3.2" fill="{ORG}"/>'
      + quad(97,30,4,ORG,2))
open(f"{OUT}/icon.svg","w").write(svg("0 0 120 120",icon,"FWUI icon"))
# web banner skyline (hero)
hs=1.7; sw=sky_w*hs; x0=(1400-sw)/2
hero=(f'<path d="M140 250 C 420 120, 760 70, 1080 92" fill="none" stroke="{ORG}" stroke-width="3" stroke-linecap="round" stroke-dasharray="0.1 12"/>'
      + quad(1104,92,9,ORG,3.4)
      + f'<path d="{sky_d}" fill="{LIME}" fill-rule="evenodd" fill-opacity=".95" transform="translate({x0:.1f} 292) scale({hs})"/>'
      + f'<rect x="0" y="292" width="1400" height="8" fill="{ORG}"/>')
open(f"{OUT}/hero-skyline.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">{hero}</svg>\n')
print("built", OUT)
