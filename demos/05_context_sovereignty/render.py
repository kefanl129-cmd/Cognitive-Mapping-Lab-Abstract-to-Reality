from pathlib import Path
from math import cos,sin,pi
from PIL import Image,ImageDraw,ImageFont
from model import HIGH_DENSITY,HIGH_VOLUME
ROOT=Path(__file__).resolve().parent;OUT=ROOT.parent/"output.demo";OUT.mkdir(exist_ok=True)
W,H=1400,900;COLORS=["#9b8cff","#4dd6e8","#ffbd59","#63e6a7"]
MORPHS=[("口语／印刷","复述率 · 引述率"),("互联网／搜索","CTR · 停留时长"),("AI／Agent","模型参照率"),("AI短剧","生成 · 剪辑保留率")]
def font(size,bold=False):
    try:return ImageFont.truetype("msyhbd.ttc" if bold else "msyh.ttc",size)
    except OSError:return ImageFont.load_default()
TITLE=font(42,True);SUB=font(18);LABEL=font(21,True);SMALL=font(16);CORE=font(25,True)
def hexagon(cx,cy,r):return [(cx+r*cos(pi/3*k),cy+r*sin(pi/3*k)) for k in range(6)]
def frame(progress=1.):
    im=Image.new("RGB",(W,H),"#07111c");d=ImageDraw.Draw(im,"RGBA");d.text((60,42),"Context Sovereignty｜上下文定义权",font=TITLE,fill="#edf6ff");d.text((62,98),"高密度信号 × 结构化解析 × 客观目标适配度　>　表面执行量",font=SUB,fill="#91a9bd");cx,cy=700,475
    for idx,(name,unit) in enumerate(MORPHS):
        angle=-pi/2+idx*pi/2;x=cx+cos(angle)*255;y=cy+sin(angle)*255;r=(132+18*idx)*(.88+.12*progress);pts=hexagon(x,y,r);col=COLORS[idx];rgb=tuple(int(col[i:i+2],16) for i in (1,3,5));d.polygon(pts,fill=rgb+(28,),outline=rgb+(150,));d.line((x,y,cx,cy),fill=rgb+(150,),width=5);d.ellipse((x-14,y-14,x+14,y+14),fill=col);box=d.textbbox((0,0),name,font=LABEL);d.text((x-(box[2]-box[0])/2,y-r*.58),name,font=LABEL,fill="#edf6ff");box=d.textbbox((0,0),unit,font=SMALL);d.text((x-(box[2]-box[0])/2,y-r*.58+34),unit,font=SMALL,fill="#b8cadd")
    d.ellipse((cx-350,cy-350,cx+350,cy+350),outline=(255,101,119,100),width=3);d.text((955,720),"外围：执行量／曝光量",font=SMALL,fill="#ff8190");pulse=18*progress;d.ellipse((cx-165-pulse,cy-165-pulse,cx+165+pulse,cy+165+pulse),fill=(99,230,167,20),outline=(99,230,167,130),width=4);d.ellipse((cx-104,cy-104,cx+104,cy+104),fill="#122a30",outline="#63e6a7",width=5)
    for i,text in enumerate(["上下文定义权","SIGNAL DENSITY","STRUCTURE","OBJECTIVE FIT"]):
        f=CORE if i==0 else SMALL;box=d.textbbox((0,0),text,font=f);d.text((cx-(box[2]-box[0])/2,cy-58+i*33),text,font=f,fill="#edf6ff" if i==0 else "#63e6a7")
    y0=820;d.rounded_rectangle((60,y0-55,650,y0+15),12,fill=(255,101,119,18),outline=(255,101,119,100));d.text((82,y0-38),"高执行量模板",font=LABEL,fill="#ff8190");d.text((285,y0-34),f"表面权力 {HIGH_VOLUME.surface_power():.2f}　定义权 {HIGH_VOLUME.sovereignty():.2f}",font=SMALL,fill="#c8d7e4");d.rounded_rectangle((750,y0-55,1340,y0+15),12,fill=(99,230,167,18),outline=(99,230,167,100));d.text((772,y0-38),"高密度约束信号",font=LABEL,fill="#63e6a7");d.text((1015,y0-34),f"表面权力 {HIGH_DENSITY.surface_power():.2f}　定义权 {HIGH_DENSITY.sovereignty():.2f}",font=SMALL,fill="#c8d7e4");return im
def svg():
    regions=[];cx,cy=700,475
    for idx,(name,unit) in enumerate(MORPHS):
        angle=-pi/2+idx*pi/2;x=cx+cos(angle)*255;y=cy+sin(angle)*255;r=132+18*idx;pts=" ".join(f"{a:.1f},{b:.1f}" for a,b in hexagon(x,y,r));regions.append(f'<polygon points="{pts}" fill="{COLORS[idx]}" fill-opacity=".12" stroke="{COLORS[idx]}"/><line x1="{x:.1f}" y1="{y:.1f}" x2="700" y2="475" stroke="{COLORS[idx]}" stroke-width="5" stroke-opacity=".6"/><text x="{x:.1f}" y="{y-r*.58:.1f}" text-anchor="middle" class="label">{name}</text><text x="{x:.1f}" y="{y-r*.58+30:.1f}" text-anchor="middle" class="small">{unit}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="900"><style>text{{font-family:Microsoft YaHei UI,sans-serif;fill:#edf6ff}}.label{{font-size:21px;font-weight:700}}.small{{font-size:16px;fill:#b8cadd}}</style><rect width="1400" height="900" fill="#07111c"/><text x="60" y="82" font-size="42" font-weight="700">Context Sovereignty｜上下文定义权</text><text x="62" y="116" class="small">高密度信号 × 结构化解析 × 客观目标适配度 &gt; 表面执行量</text>{''.join(regions)}<circle cx="700" cy="475" r="170" fill="#63e6a7" fill-opacity=".08" stroke="#63e6a7" stroke-width="4"/><circle cx="700" cy="475" r="104" fill="#122a30" stroke="#63e6a7" stroke-width="5"/><text x="700" y="445" text-anchor="middle" font-size="25" font-weight="700">上下文定义权</text><text x="700" y="480" text-anchor="middle" class="small">SIGNAL DENSITY</text><text x="700" y="510" text-anchor="middle" class="small">STRUCTURE × OBJECTIVE FIT</text></svg>'''
if __name__=="__main__":
    frame().save(OUT/"context_sovereignty_polymorphic_regions.png");(OUT/"context_sovereignty_polymorphic_regions.svg").write_text(svg(),encoding="utf-8");frames=[frame(.45+i/30*.55) for i in range(31)];frames[0].save(OUT/"context_sovereignty_polymorphic_regions.gif",save_all=True,append_images=frames[1:],duration=110,loop=0,optimize=True)
