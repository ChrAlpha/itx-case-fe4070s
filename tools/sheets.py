import shutil
from content import *
import math
from playwright.sync_api import sync_playwright
from pathlib import Path
import pymupdf as pdf
INK='#1e2929'; SOFT='#586667'; SEA='#007668'; CAD='#68797c'; COP='#edc689'; MINT='#a6e2d0';WHITE='#fff'; MB='#d8e1dd';GPU='#2c363b';PS='#8499a6';LT='#f4f6f3'
overview={'D77':'direct','F59':'flat','S56':'sandwich'}
def R(x,y,w,h,c,r=0,k='',opacity=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}" {k} opacity="{opacity}"/>'
def T(x,y,msg,size=14,fill=INK,weight=540,align='middle',k=''):
    return f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{fill}" {k}>{msg}</text>'
def circ(x,y,r,c,stroke='none',w=1,k=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{stroke}" stroke-width="{w}" {k}/>'
def L(x1,y1,x2,y2,c=SOFT,w=1,k=''):
    return f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}" {k}/>'
def path(pts,col,width=1,more=''):
    return f'<path d="M{" L".join(" ".join(map(str,p)) for p in pts)}" fill="none" stroke="{col}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {more}/>'
def arr(a,b,c=SEA,width=2,head=6):
    x,y=a;u,v=b;ang=math.atan2(y-v,x-u)
    return L(x,y,u,v,c,width)+path([(u+head*math.cos(ang+.52),v+head*math.sin(ang+.52)),(u,v),(u+head*math.cos(ang-.52),v+head*math.sin(ang-.52))],c,width)
def dim(x,y,l,s,vert=False,f=10):
    return f'<g transform="translate({x} {y}) rotate({-90 if vert else 0})">'+L(0,0,l,0,CAD,.7)+L(0,-3,0,3,CAD,.7)+L(l,-3,l,3,CAD,.7)+T(l/2,-4,s,f,SOFT,600)+'</g>'
def svg(w,h,content,attrs=''):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" {attrs}>{content}</svg>'
def fan(x,y,r,fill='#2c403d',stroke='#637579',rotor='#6f8383'):
    s=circ(x,y,r,fill,stroke,1)+circ(x,y,r*.35,rotor)
    for i in range(7):
        s+=f'<path d="M {r*.29:.2f} 0 Q {r*.55:.2f} {-r*.65:.2f} {r*.90:.2f} {-r*.23:.2f} Q {r*.84:.2f} {r*.11:.2f} {r*.36:.2f} {r*.17:.2f}Z" transform="translate({x} {y}) rotate({i*360/7})" fill="{rotor}"/>'
    return s
def fe():
    # drawn at 1 user unit per millimetre
    s=R(0,0,243.5,104,GPU,11)
    s+=path([(87,0),(181,104)],'#788687',2.1)+path([(181,0),(87,104)],'#788687',2.1)
    for i in range(16):s+=path([(190+i*2.8,8),(160+i*2.8,52),(190+i*2.8,96)],'#647477',.85)
    s+=fan(54.5,52,44,'#172124','#637379','#59696b')
    return s
def boxOutline(w,h,r=4):return R(.5,.5,w-1,h-1,'#f9fbf9',r,'stroke="#344443" stroke-width="1"')
def elevations(name):
    w,d,h=cards[name]['dims']
    s=boxOutline(w,h,5)
    if name=='D77':
        s+=R(1,1,258,146,'#566365',5)+f'<g transform="translate(12.5 21)">{fe()}</g>'+circ(229,137,5,MB)
    elif name=='F59':
        s+=R(1,1,298,302,'#576365',5)+f'<g transform="translate(52.5 177)">{fe()}</g>'+circ(25,229,6,MB)+fan(86.5,61.26,44)+fan(236,51.5,44)
        for i in range(34):
            s+=L(12+i*7.7,158,37+i*7.7,131,'#374648',2.4)
    else:
        s+=R(1,1,298,172,'#566365',4)+f'<g transform="translate(246.5 134.5) rotate(180)">{fe()}</g>'+circ(277,15,5,MB)
    return s
def footprint(name):
    w,d,h=cards[name]['dims'];u=boxOutline(w,d,4)
    if name=='D77':
        u+=R(14.5,2.24,170,170,MB,2)+R(51.5,14,95,95,MINT,2)+T(99,65,'CPU',13)
        u+=R(191.5,3,63.5,100,PS,1.8)+T(223,57,'SFX',13,WHITE)
        u+=R(191.5,103,63.5,24,COP)+R(12.5,161,243.5,41,GPU,4)+T(115,186,'4070 SUPER FE',13,WHITE)
        u+=R(156,127,92,34,MINT,1)+arr((202,157),(202,132))
    elif name=='F59':
        u+=R(2,7.6,170,1.6,INK)+R(39,9.2,95,55,MINT,2)+T(86,41,'CPU',13)
        u+=R(173.5,.75,125,63.5,PS,1.8)+T(236,37,'SFX',13,WHITE)
    else:
        u+=R(2,.6,170,8,MB)+R(13.8,.5,95,44,MINT,2)+T(61,27,'CPU',13)+R(2,44.5,170,2,INK)
        u+=R(39.5,65,104,41,GPU,3)+T(91.5,90,'FE',13,WHITE)+R(3.5,67,36,16,COP)+R(145,68,12,18,PS)
        u+=R(45.5,49.1,92,15.9,MINT,1)
    return u
def sash(name):
    w,d,h=cards[name]['dims'];f=1.08;x=(480-w*f)/2
    parts=f'<g transform="translate({x} {344-h*f}) scale({f})">'+elevations(name)+'</g>'
    parts+=dim(x-14,344,h*f,str(h),True,14)+dim(x,372,w*f,str(w),False,14)
    return svg(480,383,parts)
def top_direct():
    s=boxOutline(260,202)
    s+=R(14.5,2.24,170,170,MB,2)+R(13,4,35,155,'#b9c9c6',2)
    s+=T(31,72,'I/O',7,SOFT,650)
    s+=R(51.5,14,95,95,MINT,3)+R(86.5,16,25,91,'#8bcab8',1.5)
    s+=T(99,55,'NH-D9L',8.8,INK,650)+T(99,66,'95 × 95',7.5)+arr((119,80),(79,80),SEA,1.2,4)
    for x in [150.5,160.5]:s+=R(x,6,6.5,142,'#899a97',1.5)
    s+=T(157,111,'DDR5',6,INK,600,'middle','transform="rotate(-90,157,111)"')
    s+=R(169,27,15,52,COP,1)+T(176,53,'24-pin',6,INK,600,'middle','transform="rotate(-90,176,53)"')
    s+=R(61,119,82,38,'#c0cdca',2)+T(102,140,'M.2',8,SOFT,600)
    s+=R(191.5,3,63.5,100,PS,2)+R(191.5,103,63.5,24,COP,1)
    s+=T(223.25,43,'SFX',11,WHITE,600)+T(223.25,55,'63.5 × 100',7.5,WHITE)+T(223,68,'↑ AC',7,WHITE)+T(223,118,'DC   24',7.4)
    s+=R(12.5,161,243.5,41,GPU,3)+R(.6,160,12,40,'#566265',2)+T(108,186,'4070 SUPER FE',9,WHITE,620)
    s+=R(156,127,92,34,MINT,0,'',.79)+T(189,147,'34',9,SEA,640)+arr((202,159),(202,132),SEA,1.35,4)+arr((214,144),(258,144),SEA,1.3,4.25)
    s+=R(136,149,26,28,COP,1.4)+T(149,164,'16-pin',5.8)
    s+=T(83,9.6,'170 × 170',6.4,SOFT)
    s+=dim(0,-6,260,'260',False,8)+dim(-6,202,202,'202',True,8)
    return svg(306,242,'<g transform="translate(25,23)">'+s+'</g>')
def slice_direct():
    u=boxOutline(202,148,4)
    u+=R(0,21,41,104,GPU,4)+T(20.5,73,'FE',10,WHITE)+R(32,123,10,13,'#808c8c')
    u+=R(41,27,34,92,MINT)+arr((44,70),(71,70),SEA,1.4,5)+T(58,62,'34',10,SEA,650)
    u+=R(75,12.5,24,125,COP,1)+R(99,12.5,100,125,PS,3)
    u+=T(149,66,'SFX',13,WHITE,600)+T(149,80,'100 × 125',8.5,WHITE)
    u+=T(88,73,'24',8.5)+R(24,1,31,20,COP,2)+T(39.5,13,'20',8.5)
    u+=R(29.76,136.5,170,1.6,'#515d5d')
    u+=dim(-6,148,148,'148',True,8.6)+dim(0,-6,202,'202',False,8.6)
    return svg(245,195,'<g transform="translate(24,25)">'+u+'</g>')
def planar():
    s=boxOutline(300,304)
    s+=R(2,2,170,170,MB,3)+R(39,13.76,95,95,MINT,3)+fan(86.5,61.26,40,'#a7e1d0','#499e88','#6abcd0')+T(88,127,'47 mm',11,INK,620)
    for x in (138,148):s+=R(x,5,6.5,142,'#98aaa6',1)
    s+=R(173.5,1.5,125,100,PS,3)+T(236,49,'SFX',15,WHITE,600)+T(236,67,'125 × 100',10,WHITE)
    s+=R(173.5,101.5,125,24,COP)+T(236,117,'DC  24',10)
    s+=R(176,157,26,20,COP,2)+T(189,169,'16',9,INK)
    s+=R(52.5,177,243.5,104,GPU,8)+fan(107,229,40)
    s+=R(52,174,1.7,125,'#869791')+R(40.6,183,11.4,2,'#869791')
    s+=R(42.5,160,88,7,'#566466',1)+R(85,292.5,104,2,'#52625f')
    s+=path([(42.5,165),(42.5,179),(95,285),(95,293),(183,293),(183,280),(130.5,178),(130.5,165),(42.5,165)],'#83949b',1.1,'style="fill:#a0b2be;fill-opacity:.54"')
    s+=T(130,231,'PCIe',11,WHITE,650)+T(130,244,'背面',10,WHITE,600)
    s+=circ(242,229,46,'#4a9487','#a8d7cf',1.4)+T(242,227,'Ø 92',13,WHITE,640)+T(242,244,'排风',10,WHITE,600)
    s+=path([(189,157),(189,142),(230,142),(230,126)],'#c18b33',3)
    s+=dim(-9,304,304,'304',True,11)+dim(0,324,300,'300',False,11)
    return svg(360,350,'<g transform="translate(32,10)">'+s+'</g>')
def slim():
    s=boxOutline(107,174)
    s+=R(1,30.5,41,104,GPU,3)+T(21.5,82.5,'4070 SUPER FE',8.5,WHITE,600,'middle','transform="rotate(-90,21.5,82.5)"')
    s+=R(60.9,2,1.6,170,INK)+R(57.9,70.24,3,85,SOFT)+R(62.5,85.24,8,55,'#9bb1ab')
    s+=R(70.5,65.24,36,95,MINT,3)+T(88.5,115,'36',12,INK,650)
    s+=R(42,36.5,15.9,92,'#82d5bd',1)+arr((50,54),(50,39),SEA,1,5)
    s+=path([(50,80),(15,64),(-28,64)],SEA,1.1)+T(-26,58,'15.9',12,SEA,650,'start')
    s+=dim(0,193,107,'107',False,9)+dim(122,174,174,'174',True,9)
    return svg(220,220,'<g transform="translate(53,10)">'+s+'</g>')
def front_pair():
    # Two upright fronts on one baseline, one user unit per millimetre.
    w,d,h=data['portrait']['dims_mm'];u,v,k=data['flex']['dims_mm'];base=292
    s=f'<g transform="translate(28 {base-h})">'+R(4,260,w-8,h-260,CAD,2)+T(w/2,h-6,'底座 24',17,WHITE,600)+f'<g transform="translate({w} 0) rotate(90)">'+elevations('D77')+'</g></g>'
    s+=f'<g transform="translate(222 {base-k})">'+R(.5,.5,u-1,k-1,'#566365',5)+f'<g transform="translate(127 12.5) rotate(90)">{fe()}</g>'
    s+=R(23.75,13.25,102.5,242,'none',10.25,'stroke="#566365" stroke-width="1.5"')+'</g>'
    s+=L(12,base,378,base,CAD,1.2)+dim(20,base,h,f'{h:g}',True,18)+dim(214,base,k,f'{k:g}',True,18)
    for x,name,key,col in [(28+w/2,'D77 竖放','portrait',INK),(222+u/2,'U78','flex',SEA)]:
        s+=T(x,base+28,name,21,INK,600)+T(x,base+60,f'{data[key]["liters"]:.2f} L',30,col,600)
    return svg(382,360,s)
def flex_section():
    # Boxes use the U78 model coordinates, X to the right, Y to the rear and Z up.
    w,d,h=data['flex']['dims_mm']
    def B(a,b,m,n,c,r=0,k='',o=1):return R(a,round(h-n,2),round(m-a,2),round(n-b,2),c,r,k,o)
    def up(x,z,l,c):return arr((x,h-z),(x,h-z-l),c,1.4,4.5)
    ghost='stroke="#1e2929" stroke-width=".9" stroke-dasharray="4 3"'
    side=boxOutline(d,h,4)+B(32.26,74.5,202.26,244.5,MB,2)+B(44.3,209,187.5,246,'#b9c9c6',2)
    side+=B(95.5,112.5,190.5,207.5,MINT,3)+T(143,h-162,'NH-D9L',11,INK,650)+T(143,h-149,'110 mm',9)+up(143,178,20,SEA)
    side+=T(141,h-224,'主板 I/O ↑',9,SOFT,600)
    side+=B(43.5,11,202.8,103,MINT,0,'',.62)+B(56.5,92,198.5,108.5,'#899a97',1)+T(150,h-97.5,'DDR5',8.5,WHITE,600)
    side+=B(125.5,75,177.5,90,COP,1)+T(151.5,h-79.5,'24-pin',8.5)
    side+=B(2.5,3,43.5,246.5,GPU,4)+B(5.5,246.5,44.24,257.6,'#808c8c',1)
    side+=T(26,h-184,'4070 SUPER FE',11,WHITE,620,'middle',f'transform="rotate(-90,26,{h-184})"')+T(23,h-54,'穿透扇',9,WHITE,600)
    side+=arr((46,h-57),(200,h-57),SEA,1.6,5)+T(123,h-41,'中心至后面板 159.3',10.5,SEA,650)
    side+=B(53,106,93.5,256,PS,2)+T(77,h-184,'1U Flex ATX',12,WHITE,620,'middle',f'transform="rotate(-90,77,{h-184})"')+up(73.25,234,16,WHITE)
    side+=B(53,82,79,106,COP,1)+T(66,h-86,'DC',9)
    side+=B(52,97,99.5,123,COP,1,ghost,.72)+B(26.5,97,52,123,COP,1)+T(39.25,h-107,'16-pin',7.8)+T(76,h-107,'线束预留',8.5)
    side+=dim(-7,h,h,f'{h:g}',True,10)+dim(0,h+31,d,f'{d:g}',False,10)
    for a,b,t in [(0,43.5,'43.5'),(43.5,53,'9.5'),(53,93.5,'40.5'),(93.5,204,'110.5')]:side+=dim(a,h+15,b-a,t,False,8.5)
    front=boxOutline(w,h,4)+B(6,115,9.9,205,'#808c8c')+B(9.9,74.5,11.5,244.5,INK)+B(11.5,209,55,246,'#b9c9c6',2)+T(39,h-224,'I/O ↑',9,SOFT,600)
    front+=B(19.5,112.5,129.5,207.5,MINT,3)+T(41.2,h-157,'NH-D9L',8.3,INK,650)
    front+=circ(75,h-57,46,MINT,'#499e88',1)+T(75,h-55,'Ø 92',12,SEA,650)+T(75,h-41,'穿透扇投影',9,SEA,600)
    front+=B(11.5,92,57.5,108.5,'#899a97',1)+T(40,h-97.5,'DDR5',8.5,WHITE,600)+B(11.5,75,50,90,COP,1)+T(36.8,h-79.5,'24-pin',8)
    front+=B(59,106,140.5,256,PS,2)+T(93,h-190,'1U Flex ATX',10.8,WHITE,620)+T(93,h-176,'81.5 × 150',9.5,WHITE)+up(93,221,22,WHITE)+T(93,h-210,'AC　排风',8.5,WHITE)
    front+=B(84.75,82,114.75,106,COP,1)+T(99.75,h-91,'DC 24',9)
    front+=B(127,97,147,123,COP,1)+T(137,h-107,'20',10.5,INK,600)
    front+=B(23,3,127,246.5,'none',9,ghost)
    for a,b,t in [(59,140.5,'81.5'),(140.5,147,'6.5')]:front+=dim(a,-5,b-a,t,False,8.5)
    for a,b,t in [(0,11.5,'11.5'),(11.5,127,'115.5'),(127,147,'20')]:front+=dim(a,h+15,b-a,t,False,8.5)
    front+=dim(147,h+15,1.5,'',False)+T(150,h+11,'1.5',8.5,SOFT,600,'start')+dim(0,h+31,w,f'{w:g}',False,10)
    for a,b,t in [(0,106,'106'),(106,256,'150')]:front+=dim(w+15,h-a,b-a,t,True,8.5)
    s=f'<g transform="translate(24 17)">{T(0,-6,"侧向投影",9.5,INK,600,"start")}{side}</g><g transform="translate(262 17)">{T(0,-6,"正向投影",9.5,INK,600,"start")}{front}</g>'
    return svg(430,h+52,s)
styles="""
*{box-sizing:border-box}
:root{--ink:#1e2929;--sea:#007668;--paper:#f5f6f3;--pale:#d6dedc;--text:#485a59;--muted:#61716e}
body{margin:0;font-family:"Inter","Arial","Noto Sans CJK SC",sans-serif;font-weight:400;font-size:20px;color:var(--ink);font-variant-numeric:tabular-nums;line-height:1.53;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:1600px 1100px;margin:0}
section{width:1600px;height:1100px;position:relative;background:var(--paper);padding:42px 58px 48px;overflow:hidden;break-after:page}section:last-child{break-after:auto}
h1,h2,h3,p{margin:0}h1{font-size:42px;letter-spacing:-1.4px;line-height:1.25}h2{font-size:26px;line-height:1.25}h3{font-size:23px}p{color:var(--text)}b{font-weight:600}
header,footer,.row{display:flex;justify-content:space-between;align-items:center}
header{border-bottom:1.5px solid #afbcba;padding-bottom:19px;margin-bottom:22px}
section header div:first-child{max-width:84%} header .sig{font-weight:550;font-size:17px;line-height:1.6;text-align:right;color:#4c6462}
.eyebrow,.id{font:600 16px/1.5 "DejaVu Sans Mono",monospace;color:var(--sea);letter-spacing:1.7px;margin-bottom:7px}
.id{font-size:15px;letter-spacing:.75px;margin:0}
footer{position:absolute;bottom:26px;left:58px;right:58px;border-top:1px solid #bbc9c7;color:#556763;font-size:16px;padding-top:12px}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:21px}
.pic{width:100%;display:block;object-fit:cover;border-radius:8px}
.mini .pic{height:291px}
.mini h2{font-size:25px;font-weight:600}
.mini .row{margin-top:15px;margin-bottom:6px}
.vol{font:560 39px/1.1 Arial;color:var(--ink);letter-spacing:-1px}
.vol i{font-size:25px;font-style:normal;color:var(--sea)}
.mini p{font-size:18px;line-height:1.5}
.mini .mm{font-size:19px;font-weight:bold;color:#3c5756;margin-bottom:5px}
.overview{margin-top:22px;border-top:1px solid #bdc7c5;padding-top:15px}
.overview .tag{font-size:17px;color:var(--text);font-weight:450}
.outs{margin-top:4px;display:grid;grid-template-columns:repeat(3,1fr);gap:21px;justify-items:center}
.outs svg{display:block;height:317px;width:100%}
.tag{font-size:18px;color:var(--muted)}
.green{color:var(--sea)}
.dimline{font-size:16px;color:var(--muted);padding:0 3px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:26px}.two.cad{grid-template-columns:1.07fr .93fr}
.frame{background:white;padding:20px 24px 18px;border:1px solid var(--pale);border-radius:10px}
.cad .frame>svg{height:458px;width:100%;display:block;margin-top:7px}
.frame h2{font-weight:570;font-size:23px}
.frame p{font-size:18px;color:var(--text)}
.subnote{margin-top:12px;display:flex;align-items:center;gap:17px}
.subnote b{font-size:21px;white-space:nowrap}
.callouts{display:grid;grid-template-columns:repeat(3,1fr);gap:32px;margin-top:25px}
.callouts>div{border-top:2px solid #aabab7;padding-top:16px}
.callouts p{font-size:19px;margin-top:8px}
.callouts strong{display:block;color:var(--sea);font:550 33px/1.3 Arial;letter-spacing:-.4px;margin:5px 0 1px}
.plans .frame > svg{display:block;width:100%;height:545px;margin:12px 0}
.plans .frame p{font-size:19px}
.plans .frame p+p{margin-top:11px}
.plans .frame p b{color:var(--sea);font-weight:600}
.flex{display:grid;grid-template-columns:1fr 590px;gap:24px}.flex .frame>svg{display:block;width:100%;height:508px;margin:8px 0 6px}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:16px 20px}.shots .pic{height:282px}.shots p{font-size:17px;margin-top:7px}
.shots .pair{background:white;border:1px solid var(--pale);padding:10px 8px 6px}.shots .pair svg{display:block;width:100%;height:100%}
.risk{border-top:1.3px solid #abbab8;margin-top:15px;padding-top:16px;font-size:18px;display:flex;align-items:center;gap:23px;color:var(--text)}
.risk b{font-size:21px;color:var(--ink);white-space:nowrap}
table{width:100%;border-collapse:collapse;font-size:19px}th{text-align:left;padding:10px 20px;background:#263534;color:white;font-weight:550}td{padding:9px 20px;border-bottom:1px solid #ccd4d2}
td:first-child{color:var(--sea);font-weight:600}tr:nth-child(odd) td{background:#ebefed}th:last-child,td:last-child{text-align:right}
.read{font-size:18px;color:var(--text);margin:13px 0 22px}
.lab p{font-size:18px;margin-top:12px}.lab h2{font-size:22px}
.links{margin-top:20px;border-top:1px solid #adb9b7;padding-top:14px}.links p,.links div{font-size:17px;line-height:1.92}
a{color:var(--sea);text-underline-offset:3px;text-decoration-color:#72a69d;white-space:nowrap}.links h2{font-size:20px;margin-bottom:7px}
"""
def head(n,k,t,detail):
    return f'<section><header><div><p class="eyebrow">4070 SUPER FE　 /　{k}</p><h1>{t}</h1></div><div class="sig">{detail}</div></header>'
def foot(n,txt):return f'<footer><div>{txt}</div><span class="id">FE　 /　 {n:02d}　OF　06</span></footer></section>'
def blocks(data):
    return '<div class="callouts">'+''.join(f'<div><h3>{h}</h3><strong>{r}</strong><p>{p}</p></div>' for h,r,p in data)+'</div>'
def sheet_one():
    page=head(1,'LAYOUT STUDY','一张公版卡，三种 SFX 布局','Ryzen 7 7700　 /　 MSI MPG B650I EDGE WIFI<br>SFX 以 2024 SF750 为参考　 /　 1U 直插见第 5 页')
    page+='<div class="three">'
    for code,shot,name,v,d,desc in [
        ('D77','hero','01　显卡直插','7.77','260 × 202 × 148 mm','立放 SFX，CPU 预留 110 mm 双塔。<br>显卡直接入槽，体积比原方案增加约 2.0 L。'),
        ('F59','flat','02　单层平铺','5.93','300 × 65 × 304 mm','穿透扇对着背面开口，CPU 用 47 mm 下压。<br>比原方案增加 150 mL，需解决转接线横移。'),
        ('S56','slim','03　错位夹心','5.59','300 × 107 × 174 mm','横放、36 mm 下压，体积比原方案少 193 mL。<br>最窄风隙约 15.9 mm，转接线折返待验证。')]:
        src=Path('work/tile-'+shot+'-1024.png').resolve().as_uri()
        page+=f'<div class="mini"><img class="pic" src="{src}"><div class="row"><h2>{name}</h2><span class="vol">{v} <i>L</i></span></div><p class="mm">{d}</p><p>{desc}</p></div>'
    page+='</div><div class="overview row"><h3>相同比例的正面轮廓</h3><span class="tag">上方效果图分别取景　 /　 下方正投影采用相同比例　 /　 单位 mm</span></div>'
    page+='<div class="outs">'+''.join(sash(t) for t in overview)+'</div>'+foot(1,'体积按外接长方体计算，含原装挡片与内部供电空间。外部插头、额外支架不计。原 v01 为 176 × 108 × 304 mm，约 5.78 L。')
    return page
def sheet_two():
    p=head(2,'DIRECT　 /　 D77','直插的高度取决于显卡供电','260 × 202 × 148 mm　 /　 7.77 L<br>主板平放　 /　 显卡向左出线　 /　 电源向后出线')
    p+='<div class="two cad"><div class="frame"><div class="row"><h2>俯视 · 电源塞进显卡长出的部分</h2><span class="id">XY</span></div>'+top_direct()+'<p>244 − 170 − 63.5 = 10.5 mm 是三件名义长度差。错开后，主板边缘与电源外壳相距 7 mm。CPU 散热器在板上方，保留侧向出风。</p></div>'
    p+='<div class="frame"><div class="row"><h2>侧向投影 · 穿透风道与侧边供电</h2><span class="id">YZ</span></div>'+slice_direct()+'<p>穿透扇中心到电源外壳 58 mm。模组接头区暂取 24 mm，中心净距 34 mm。内存局部更近。供电和风道在不同位置，图中叠加投影。</p></div></div>'
    p+=blocks([
        ('保留原卡挡片的几何参考','7.43–7.50 L','244 加 11.43 mm 挡片，按 147 mm 高度估算。按 PCIe 参考截面取 197.85 mm 深时为 7.43 L。用本模型的 199.76 mm 净深则为 7.50 L，均未留边框余量。'),
        ('20 mm 一体直角线','148 mm　/　7.77 L','底部堆叠 11.5 + 插卡后 115.5 + 供电净空 20 + 盖片 1。CPU 净高 126.5 mm，也可研究 125 mm NH-U9S。图示仍为 110 mm NH-D9L。'),
        ('36 mm 常规走线','164 mm　/　8.61 L','同一底面每增加 1 mm 就多 52.5 mL。按 NVIDIA 常规线材预算，高度增加 16 mm，约多 0.84 L。接好线后再量最高点并留出余量。')])
    p+=foot(2,'上方为包络投影，单位 mm。FE 风道内未计完整线束。若竖放并另加 24 mm 进气底座，外包络约 8.49 L，顶部插头仍需单独复核。')
    return p
def sheet_three():
    p=head(3,'RISER LAYOUTS　 /　 F59 + S56','同在 5 L 级，穿透扇后面差了什么','FE 两面都需要留出气流路径<br>绿色为风道或散热器　 /　 暖色为供电预留')
    p+='<div class="two plans"><div class="frame"><div class="row"><h2>平铺 · 单独给穿透扇开窗</h2><span class="id">300 × 65 × 304</span></div>'+planar()+'<p><b>正面投影</b>　显卡插头放在 SFX 下方的 75.5 mm 空档。背面有 23 mm，转接线沿实心背板走。Ø92 mm 穿透扇正对 Ø98 mm 开口。</p><p><b>装配难点</b>　转接线路径示意约 155 mm，左右错位 52.5 mm。需实测接头方向、弯折及 PCIe 4.0 ×16。电源两面总计只有 1.5 mm 面板与公差预算。</p></div>'
    p+='<div class="frame"><div class="row"><h2>夹心 · 穿透扇处的横截面</h2><span class="id">300 × 107 × 174</span></div>'+slim()+'<p><b>侧面投影</b>　经过穿透扇的切面上，主板距显卡约 18.9 mm，背板处约 15.9 mm。电源在图外，沿显卡长度方向紧邻主板。原卡与电源最小间隔约 1 mm。</p><p><b>装配难点</b>　转接线两端方向相反，当前只放了两端座。内存装后高度若从 44 增至 46 mm，最窄风隙会缩至 13.9 mm。横放后显卡 I/O 朝右，主板 I/O 朝左。</p></div></div>'
    p+='<div class="risk"><b>对照原 v01</b><span>旧版把金手指和供电画在同侧，且 I/O 向下。按实卡两条边重新留空间，并依手册改为横放。12–15 mm 原始风隙仍有热风险，投影图无法预测温度。</span></div>'
    p+=foot(3,'单位 mm。两图分别放大取景。平铺采用 AXP90-X47 FULL，夹心采用 AXP90-X36。外部净空、支架尺寸和实机噪声尚未确定。')
    return p

def portrait():
    p=head(4,'DIRECT　 /　 UPRIGHT','同一台直插机身，竖起来能省多少桌面','148 × 202 × 284 mm　 /　 含底座 8.49 L<br>显卡与主板接口向上　 /　 SFX 风扇向下')
    p+='<div class="three">'
    for f,label in [('tower-1420','正面　/　保留 FE 原装外框'),('tower_inside-1170','内部　/　下置 SFX，主板贴左侧'),('vertical_back-1100','背面　/　交流线直出，顶部 I/O')]:
        src=Path('work/'+f+'.png').resolve().as_uri()
        p+='<div><img class="pic" style="height:499px" src="'+src+'"><p style="margin-top:10px;font-size:18px">'+label+'</p></div>'
    p+='</div>'
    p+=blocks([
        ('占桌面积','525 → 299 cm²','直插机身转向后，底面从 260 × 202 变为 148 × 202 mm，减少约 43%。平铺竖放约 195 cm²，横放夹心约 321 cm²。均未计线材与通风净空。'),
        ('底部进气','24 mm　/　+0.72 L','显卡与主板 I/O 朝上，避开手册明示的向下安装。24 mm 底座给 SFX 风扇进气，须实测阻力。支撑高度每增加 1 mm，约多 30 mL。'),
        ('通风与稳定性','148 × 202 mm','穿透扇预期朝侧面排风，CPU 排风朝上。显卡接口位于顶面下约 12 mm。需核实插拔空间、底部风扇进气、热回流和抗倾覆。')])
    p+=foot(4,'竖放共用直插机身与供电预算，I/O 朝上。NVIDIA 安装手册 p.10 要求挡片避免朝下，旧版向下出线的摆法已调整。')
    return p
def flex():
    p=head(5,'DIRECT　 /　 FLEX ATX','换用 1U 电源，竖放直插能压到多小','148.5 × 204 × 259 mm　 /　 含脚垫 7.85 L<br>显卡直插　 /　 显卡、主板与交流接口向上')
    p+='<div class="flex"><div class="frame"><div class="row"><h2>U78 · 电源立在显卡与 CPU 塔散之间</h2><span class="id">YZ　 /　 XZ</span></div>'+flex_section()
    p+='<p>穿透扇中心正对后面板，但内存、24 针和 DC 出线会局部挡住 Ø92 投影盘。电源右侧只留 6.5 mm 走薄线。线长、接头插满后的净空和电源进气温度都要实测。</p></div><div class="shots">'
    for f,label in [('flex-1420','正面　/　FE 外露，每边搭接 1.5 mm'),('flex_inside-1300','内部　/　电源夹在卡与塔散之间'),('flex_back-1100','背面　/　穿透风朝后，顶部出线')]:
        src=Path('work/'+f+'.png').resolve().as_uri()
        p+=f'<div><img class="pic" src="{src}"><p>{label}</p></div>'
    p+='<div><div class="pic pair">'+front_pair()+'</div><p>对比　/　同比例正面，单位 mm</p></div></div></div>'
    p+=blocks([
        ('相对 D77 竖放','8.49 → 7.85 L　/　−7.6%','主要省去 24 mm 进气底座。沿用同款外露前框的 SFX 钣金方案为 8.71 L。U78 下边框收至 3.7 mm。'),
        ('同一基准的算术参考','7.50 L','147 × 199.76 × 255.43 mm，沿用直插基准和 20 mm 供电。未含机框，电源走线未证实，并非绝对极限。'),
        ('36 mm 常规走线','164.5 mm　/　8.69 L','仅为算术推算，每宽 1 mm 约多 52.8 mL。20 mm 须用专用直角线，本电源尚无经确认可用的线材。')])
    p+=foot(5,'名义包络投影，虚线为被遮挡或叠加的轮廓。电源外形参考 <a href="https://www.athenapower.com/product/power-supply/flex-atx/ap-mfatx80p868">Athena Power AP-MFATX80P868 800 W</a>，不构成电源或线材的选购建议。')
    return p
def sheet_four():
    p=head(6,'MEASUREMENT　 /　 FIT CHECK','打样前，先锁定这几组实测值','五组 STEP 与 GLB 已分别回读<br>包络验证　 /　 机框、硬件占位与接口仍为概念')
    p+='<table><thead><tr><th>布局</th><th>外包络 mm</th><th>CPU 散热</th><th>穿透扇后的空间</th><th>相对 v01</th></tr></thead><tbody>'
    for row in [('直插','260 × 202 × 148','NH-D9L 110 mm','中心 34 mm，模组接头按 24 mm 计','+34.5%'),('直插 1U 竖放','148.5 × 204 × 259','NH-D9L 110 mm','中心 159.3 mm，内存、24 针与 DC 局部遮挡','+35.8%'),('平铺','300 × 65 × 304','AXP90-X47 FULL 47 mm','扇盘投影内无主板、电源或线带','+2.6%'),('夹心','300 × 107 × 174','AXP90-X36 36 mm','15.9–18.9 mm，仍对着主板背面','−3.3%'),('原 v01','176 × 108 × 304','AXP90-X36 36 mm','12–15 mm，来自原始模型','基准')]:
        p+='<tr>'+''.join('<td>'+i+'</td>' for i in row)+'</tr>'
    p+='</tbody></table><div class="read">只摆 170 × 170 × 49、244 × 112 × 41、125 × 100 × 63.5 三个正交硬盒，夹心可到 4.80 L，平铺可到 4.83 L。两者都未含结构、接口、供电与风道。</div>'
    p+='<div class="two lab"><div class="frame"><h2>机械尺寸与线材</h2><p><b>01　显卡实装</b>　量主板元件面至卡顶、接好线后的净高和插槽中心至风扇面的距离。模型依次按 115.5、135.5 和 37.5 mm 预留，接头必须留有余量。</p><p><b>02　外框与接口</b>　量显卡圆角、挡片两端、接口外伸和拔插空间。D77 正面开口按 R12.2、显卡按 R11 留缝。方角硬盒会相交。U78 开口 R9.5，每边搭接 1.5 mm。</p><p><b>03　电源</b>　确认实际型号、模组位置和 16 针锁扣朝向。选对应电源的一体线，插到底后不得靠盖板压弯。电源保持原装封闭。Flex 另量线长与 6.5 mm 走线侧。</p></div>'
    p+='<div class="frame"><h2>原型验证顺序</h2><p><b>04　干装</b>　先装主板、卡、散热和电源，再试所有线材与外部插头。复核承重、绝缘、拆装、CPU 风扇间隙、各开口以及平铺和竖放机身的稳定性。</p><p><b>05　链路</b>　用同一显卡做直插对照。转接方案在负载下回读 PCIe 4.0 ×16，并测试冷启动、唤醒和持续负载，排查降速及总线错误。</p><p><b>06　散热</b>　同室温、同功率和风扇策略下，对比裸机与装壳的游戏、CPU 单负载和双负载。记录 CPU、GPU 热点、SSD、电源进气温度、风扇转速及噪声。</p></div></div>'
    p+='<div class="links"><h2>尺寸与外形依据</h2><div>'+'　 ·　 '.join(f'<a href="{url}">{tag}</a>' for tag,url in links)+'</div></div>'
    p+=foot(6,'STEP 单位 mm，GLB 单位 m。风扇叶片与部分线材仅在网格里显示。已查名义尺寸，实际装配、温升和加工细节待验证。')
    return p
def makepages():
    for k,v in overview.items(): cards[k]['dims']=data[v]['dims_mm']
    html='<html lang="zh-CN"><meta charset="utf-8"><style>'+styles+'</style>'+sheet_one()+sheet_two()+sheet_three()+portrait()+flex()+sheet_four()+'</html>'
    f=Path("work/sheets.html").resolve();f.write_text(html)
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=shutil.which('chromium') or shutil.which('chromium-browser'),headless=True)
        tab=b.new_page(viewport={'width':1600,'height':1100},device_scale_factor=1)
        tab.goto(f.as_uri());tab.evaluate("document.fonts.ready")
        tab.emulate_media(media='print')
        print(tab.evaluate("""Array.from(document.querySelectorAll('section')).map(el=>{const nodes=[...el.children], z=nodes.at(-1).getBoundingClientRect(), yy=nodes.at(-2).getBoundingClientRect();return [el.scrollHeight,el.scrollWidth,Math.round(z.top-yy.bottom)]})"""))
        for i,el in enumerate(tab.locator('section').all()):
            el.screenshot(path='work/sheet'+str(i+1)+'.png')
        tab.pdf(path='export/FE4070S-layouts.pdf',print_background=True,prefer_css_page_size=True)
        b.close()
    d=pdf.open('export/FE4070S-layouts.pdf'); print('PDF',len(d),'pages',[(len(p.get_text()),len(p.get_links())) for p in d])
if __name__=='__main__':makepages()
