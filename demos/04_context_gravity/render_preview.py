from pathlib import Path
from math import sin,pi
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parent;OUT=ROOT.parent/"output.demo";OUT.mkdir(exist_ok=True)
W,H=1280,720;N=[("刷卡失败",130,390,.22),("缺少300日元",280,260,.10),("约定归还",430,390,.12),("寻找零钱",585,230,.28),("发现500日元",740,385,.09),("夜间步行",720,545,.92),("返回车站",960,265,.58),("完成交付",1140,390,.82)];GOOD=list(zip(range(7),range(1,8)));BAD=[(0,5),(5,7)]
def font(name,size):
    try:return ImageFont.truetype(name,size)
    except OSError:return ImageFont.load_default()
F=font("msyh.ttc",22);S=font("msyh.ttc",15);T=font("msyhbd.ttc",38)
def draw_frame(step=0,total=1):
    im=Image.new("RGB",(W,H),"#07111c");d=ImageDraw.Draw(im,"RGBA");pulse=(sin(step/total*2*pi)+1)/2
    d.ellipse((70,140,650,650),fill=(71,215,232,16),outline=(145,169,189,35),width=2);d.ellipse((330,140,890,650),fill=(99,230,167,12),outline=(145,169,189,30),width=2);d.ellipse((470,340,980,760),fill=(255,189,89,int(20+20*pulse)))
    d.text((55,38),"AI 上下文引力场",font=T,fill="#edf6ff");d.text((57,88),"偏序图 × 加权连通路径 × 马太—虹吸反馈 × 约束门",font=S,fill="#91a9bd")
    for a,b in GOOD:d.line((N[a][1],N[a][2],N[b][1],N[b][2]),fill=(71,215,232,115),width=3)
    for a,b in BAD:d.line((N[a][1],N[a][2],N[b][1],N[b][2]),fill=(255,101,119,int(110+80*pulse)),width=6)
    for i,(label,x,y,freq) in enumerate(N):
        r=int(10+20*freq+(5*pulse if i==5 else 0));color="#ffbd59" if i==5 else "#63e6a7" if i==7 else "#47d7e8";d.ellipse((x-r,y-r,x+r,y+r),fill=color);box=d.textbbox((0,0),label,font=F);d.text((x-(box[2]-box[0])/2,y+r+9),label,font=F,fill="#edf6ff")
    p=step/max(1,total-1)*len(GOOD);k=min(len(GOOD)-1,int(p));u=p-k;a,b=GOOD[k];x=N[a][1]+(N[b][1]-N[a][1])*u;y=N[a][2]+(N[b][2]-N[a][2])*u;d.ellipse((x-7,y-7,x+7,y+7),fill="white")
    d.text((55,670),"连接 ≠ 最合理　|　最合理语境序列 = 偏序约束下的最优加权连通路径",font=S,fill="#91a9bd");return im
if __name__=="__main__":
    frames=[draw_frame(i,36) for i in range(36)];frames[0].save(OUT/"context_gravity_spatial_model.gif",save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True);draw_frame(22,36).save(OUT/"context_gravity_spatial_model_preview.png")
