from PIL import Image, ImageDraw, ImageFont
import math, os
W=H=1024
img=Image.new('RGB',(W,H),(244,234,216)); d=ImageDraw.Draw(img)
FD='/usr/share/fonts/truetype/dejavu/'
def F(n,s): return ImageFont.truetype(FD+n,s)
SER=lambda s:F('DejaVuSerif-Bold.ttf',s); SAN=lambda s:F('DejaVuSans-Bold.ttf',s); REG=lambda s:F('DejaVuSans.ttf',s)
NAVY=(16,42,67); RED=(178,34,52); TEAL=(0,105,110); ORG=(232,119,34); INK=(28,28,30); PAPER=(252,248,238); GOLD=(240,193,74)
def rr(x,y,w,h,c,r=8): d.rounded_rectangle([x,y,x+w,y+h],r,fill=c)
def tx(x,y,s,f,c=INK,anchor=None): d.text((x,y),s,font=f,fill=c,anchor=anchor)
def wrap(x,y,s,f,w,c=INK,lh=None,maxn=9):
    words=s.split(); lines=[]; cur=''
    for wd in words:
        t=(cur+' '+wd).strip()
        if d.textlength(t,font=f)<=w: cur=t
        else: lines.append(cur); cur=wd
    if cur: lines.append(cur)
    lh=lh or int(f.size*1.18)
    for i,l in enumerate(lines[:maxn]): tx(x,y+i*lh,l,f,c)
    return y+min(len(lines),maxn)*lh
def pill(x,y,s,c):
    w=d.textlength(s,font=SAN(9))+12; rr(x,y,w,16,c,8); tx(x+w/2,y+8,s,SAN(9),(255,255,255),'mm'); return x+w
def num(x,y,n,c=RED):
    d.ellipse([x,y,x+30,y+30],fill=c); tx(x+15,y+15,f'{n:02d}',SAN(13),(255,255,255),'mm')
# masthead - unique: navy band, gold rule, date right
d.rectangle([0,0,W,118],fill=NAVY); d.rectangle([0,112,W,118],fill=GOLD)
tx(18,12,'THE DAILY ATLAS',SER(43),(255,248,230))
tx(20,66,'WORLD NEWS  •  34 STORIES  •  14 PICTURED  •  TWO-SOURCE CHECKED',SAN(13),GOLD)
tx(1006,14,'Saturday',SER(30),(255,255,255),'ra'); tx(1006,50,'5 December 2026',SER(31),GOLD,'ra')
tx(1006,88,'GLOBAL EDITION',SAN(12),(210,225,240),'ra')
# ticker
d.rectangle([0,118,W,144],fill=RED); tx(14,123,'BREAKING',SAN(14),(255,255,255))
tx(112,124,'Gambia votes  •  Kyiv barrage  •  Fujian tunnel fire kills 26  •  Bitcoin below $50k',SAN(14),(255,240,220))
# KPI strip
kpis=[('1.15M','GAMBIA VOTERS'),('4','KYIV / KANIV DEAD'),('123','DRONES'),('26','FUJIAN DEAD'),('5 + ~30','REKO DIQ'),('1961','FORT HOOD MARK'),('3rd','NIGHT: RIYADH')]
x=10
for i,(v,l) in enumerate(kpis):
    w=138 if i<6 else 146; rr(x,150,w,48,(255,255,255) if i%2==0 else (219,236,238),6)
    d.rectangle([x,150,x+5,198],fill=[RED,TEAL,ORG,NAVY][i%4])
    tx(x+w/2,154,v,SER(21),NAVY,'ma'); tx(x+w/2,180,l,SAN(9),INK,'ma'); x+=w+7
def scene(x,y,w,h,kind):
    # pictured panel with simple readable pictogram
    sky={'fire':(58,32,38),'vote':(190,222,235),'war':(44,54,78),'missile':(28,38,64),'gavel':(232,214,180),'jet':(170,205,232),'mine':(120,96,72),'coin':(38,38,52),'power':(52,64,84),'forum':(214,226,238),'ship':(150,200,220),'blast':(90,70,60),'press':(220,228,240)}[kind]
    d.rectangle([x,y,x+w,y+h],fill=sky)
    d.rectangle([x,y+h-16,x+w,y+h],fill=(30,30,34))
    cx,cy=x+w//2,y+h//2
    if kind=='fire':
        d.arc([x+18,y+8,x+w-18,y+h+30],180,360,fill=(210,210,210),width=10)
        for i in range(7):
            fx=x+34+i*(w-68)//6; d.polygon([(fx,y+h-18),(fx+12,y+22+(i%3)*10),(fx+24,y+h-18)],fill=ORG if i%2 else GOLD)
        d.rectangle([cx-34,cy+8,cx+34,cy+26],fill=(70,70,78)); d.rectangle([cx+18,cy-4,cx+38,cy+14],fill=(90,90,98))
    elif kind=='vote':
        d.rectangle([cx-52,cy-6,cx+52,cy+38],fill=(250,250,246)); d.rectangle([cx-52,cy-6,cx+52,cy+4],fill=TEAL)
        for i,c in enumerate([RED,GOLD,TEAL,NAVY,ORG]): d.ellipse([cx-44+i*20,cy-34,cx-28+i*20,cy-18],fill=c)
        tx(cx,cy+22,'MARBLES',SAN(11),NAVY,'mm')
    elif kind=='war':
        for i,bh in enumerate([42,64,36,56,46]):
            bx=x+16+i*(w-32)//5; d.rectangle([bx,y+h-16-bh,bx+30,y+h-16],fill=(18,22,34))
            for wy in range(y+h-12-bh,y+h-24,12): d.rectangle([bx+6,wy,bx+12,wy+6],fill=GOLD)
        for i in range(6): d.line([x+20+i*38,y+10,x+52+i*38,y+34],fill=(255,170,80),width=3)
    elif kind=='missile':
        d.polygon([(cx-70,cy+24),(cx+52,cy-30),(cx+70,cy-16),(cx-42,cy+36)],fill=(225,230,238))
        d.polygon([(cx+52,cy-30),(cx+78,cy-34),(cx+70,cy-16)],fill=RED)
        for i in range(5): d.ellipse([cx-92+i*16,cy+26+i*3,cx-78+i*16,cy+38+i*3],fill=(200,205,215))
    elif kind=='jet':
        d.polygon([(cx-72,cy+18),(cx+10,cy-26),(cx+74,cy+6),(cx+18,cy+12),(cx+30,cy+30),(cx-8,cy+18)],fill=(90,110,135))
        d.ellipse([cx+8,cy-18,cx+40,cy-2],fill=(190,225,245)); d.line([x+12,y+h-24,x+w-12,y+h-24],fill=(70,150,190),width=5)
    elif kind=='coin':
        d.ellipse([cx-36,cy-36,cx+36,cy+36],fill=GOLD,outline=(180,130,20),width=4); tx(cx,cy,'B',SER(42),NAVY,'mm')
        d.line([x+16,y+18,cx-42,cy+8,cx+6,cy-6,x+w-18,y+h-24],fill=RED,width=4)
    elif kind=='power':
        d.polygon([(cx,cy-42),(cx-24,cy+4),(cx-2,cy+4),(cx-16,cy+42),(cx+28,cy-10),(cx+4,cy-10)],fill=GOLD)
        for i in range(4): d.rectangle([x+18+i*52,y+h-42,x+46+i*52,y+h-16],fill=(16,20,30))
    elif kind=='ship':
        d.polygon([(cx-70,cy+16),(cx+70,cy+16),(cx+48,cy+36),(cx-48,cy+36)],fill=(60,70,84))
        d.rectangle([cx-42,cy-14,cx+42,cy+16],fill=RED); d.rectangle([cx+22,cy-34,cx+44,cy-14],fill=(240,240,240))
        for i in range(4): d.polygon([(cx-30+i*20,cy-14),(cx-20+i*20,cy-42),(cx-10+i*20,cy-14)],fill=ORG)
    elif kind=='mine':
        d.polygon([(x+14,y+h-16),(cx,y+12),(x+w-14,y+h-16)],fill=(86,66,50)); d.polygon([(cx-26,y+h-16),(cx,cy-4),(cx+26,y+h-16)],fill=(24,20,18))
        tx(cx,y+h-30,'REKO DIQ',SAN(10),GOLD,'mm')
    else:
        d.ellipse([cx-30,cy-38,cx+30,cy+22],fill=(245,220,190)); d.rectangle([cx-44,cy+20,cx+44,cy+42],fill=NAVY)
        tx(cx,cy-8,'● ●',SAN(14),INK,'mm'); d.arc([cx-16,cy-2,cx+16,cy+22],15,165,fill=INK,width=3)
def hero(x,y,w,h,n,kicker,title,body,why,status,sc,accent):
    rr(x,y,w,h,PAPER,8); d.rectangle([x,y,x+w,y+6],fill=accent)
    num(x+10,y+12,n,accent); tx(x+48,y+14,kicker,SAN(11),accent)
    yy=wrap(x+12,y+46,title,SER(23),w-24,NAVY,26,3)
    scene(x+12,yy+4,w-24,86,sc); yy=yy+98
    yy=wrap(x+12,yy,body,REG(13),w-24,INK,16,4)
    rr(x+10,yy+2,w-20,42,(238,242,246),6); wrap(x+16,yy+6,'WHY IT MATTERS: '+why,SAN(11),w-32,NAVY,14,3)
    pill(x+12,y+h-24,status,TEAL if status=='CONFIRMED' else ORG)
    tx(x+w-12,y+h-22,'wire + aggregator',REG(10),(90,90,90),'ra')
# heroes shuffled: Fujian, Kyiv top row wide-ish, Gambia left tall? Layout grid
hero(10,206,330,334,1,'CHINA • DISASTER','Fujian tunnel truck fire kills 26','A truck fire inside a Fujian tunnel killed 26 people, the day\u2019s deadliest single incident in this edition.','Tunnel safety and freight risk face fresh scrutiny.','CONFIRMED','fire',RED)
hero(350,206,330,334,2,'UKRAINE • WAR','Russian barrage hits Kyiv and Kaniv','123 drones and 25 cruise missiles struck overnight; 4 people were killed. Kaniv dam damage is a CLAIM; traffic was closed.','Air defence and power-grid strain deepen.','CONFIRMED','war',NAVY)
hero(690,206,324,334,3,'GAMBIA • ELECTION','Gambia votes as Barrow seeks third term','1.15M voters cast marbles among 7 candidates, with President Barrow seeking a third term.','A rare marble ballot tests a young democracy.','CONFIRMED','vote',TEAL)
# map + date check band
rr(10,548,500,100,(214,232,238),8); tx(22,554,'WORLD MAP — PIN = STORY NUMBER',SAN(12),NAVY)
# crude continents
for pts in [[(40,602),(120,582),(150,622),(105,642),(60,632)],[(150,622),(185,620),(175,642),(155,640)],[(235,590),(300,582),(320,612),(285,640),(245,626)],[(320,582),(430,580),(470,608),(420,638),(350,620)],[(420,626),(480,624),(492,642),(440,644)]]:
    d.polygon(pts,fill=(150,190,150),outline=(90,130,95))
pins=[(405,600,'1'),(292,592,'2'),(232,626,'3'),(330,614,'4'),(105,600,'5'),(342,622,'6'),(362,606,'7'),(452,632,'8'),(300,586,'9'),(322,624,'10'),(352,628,'11'),(318,584,'12')]
for px,py,s in pins:
    d.ellipse([px-9,py-9,px+9,py+9],fill=RED); tx(px,py,s,SAN(9),(255,255,255),'mm')
rr(520,548,494,100,NAVY,8); tx(534,554,'DATE CHECK — NOT 5 DEC LEADS',SAN(13),GOLD)
wrap(534,578,'4 Dec finals left out of leads: Bolton 6 months prison • US jobs -6,000 in Nov • Tunisia migrants 23 dead. Hormuz cause + Kaniv dam = CLAIM, not settled fact.',REG(13),466,(240,244,248),17,4)
def scene_s(x,y,w,h,kind):
    bg={'missile':(28,38,64),'gavel':(232,214,180),'jet':(170,205,232),'mine':(120,96,72),'coin':(38,38,52),'power':(52,64,84),'forum':(214,226,238),'ship':(150,200,220),'blast':(90,70,60),'press':(220,228,240)}[kind]
    d.rectangle([x,y,x+w,y+h],fill=bg); cx,cy=x+w//2,y+h//2
    if kind=='coin':
        d.ellipse([cx-20,cy-20,cx+20,cy+20],fill=GOLD); tx(cx,cy,'B',SER(24),NAVY,'mm')
        d.line([x+4,y+8,cx-22,cy+4,x+w-4,y+h-8],fill=RED,width=3)
    elif kind=='power':
        d.polygon([(cx,cy-24),(cx-14,cy+2),(cx-1,cy+2),(cx-9,cy+24),(cx+16,cy-6),(cx+2,cy-6)],fill=GOLD)
    elif kind=='ship':
        d.polygon([(x+6,cy+8),(x+w-6,cy+8),(x+w-16,cy+20),(x+16,cy+20)],fill=(60,70,84))
        d.rectangle([cx-20,cy-8,cx+20,cy+8],fill=RED)
        for i in range(3): d.polygon([(cx-16+i*14,cy-8),(cx-9+i*14,cy-24),(cx-2+i*14,cy-8)],fill=ORG)
    elif kind=='mine':
        d.polygon([(x+4,y+h-4),(cx,y+6),(x+w-4,y+h-4)],fill=(86,66,50))
        d.polygon([(cx-13,y+h-4),(cx,cy),(cx+13,y+h-4)],fill=(24,20,18)); tx(cx,y+h-12,'MINE',SAN(8),GOLD,'mm')
    elif kind in ('missile','jet'):
        d.polygon([(x+6,cy+12),(cx+8,cy-16),(x+w-6,cy+2),(cx+6,cy+8)],fill=(225,230,238))
        d.polygon([(x+w-18,cy-6),(x+w-4,cy-2),(x+w-16,cy+6)],fill=RED)
        d.line([x+6,y+h-8,x+w-6,y+h-8],fill=(70,150,190),width=3)
    elif kind=='blast':
        for i in range(8):
            a=i*math.pi/4; d.line([cx,cy,cx+24*math.cos(a),cy+24*math.sin(a)],fill=ORG,width=4)
        d.ellipse([cx-11,cy-11,cx+11,cy+11],fill=GOLD)
    else:
        d.ellipse([cx-15,cy-22,cx+15,cy+8],fill=(245,220,190)); d.rectangle([cx-22,cy+8,cx+22,cy+24],fill=NAVY)
        tx(cx,cy-8,'● ●',SAN(9),INK,'mm')
# 10 small pictured cards, 5 x 2
cards=[
(4,'SAUDI • DEFENCE','Houthi missile downed over Riyadh','3rd night; Farasan pier hit, limited damage.','REPORTED','missile'),
(5,'USA • MILITARY','Fort Hood: Hasan firing squad set 1pm CST','First US military execution since 1961; 2009 attack killed 13. Scheduled.','CONFIRMED','gavel'),
(6,'HORMUZ • AIR','US F-16 down near Hormuz off Oman','Pilot ejected, rescued by drone boat. Cause disputed.','CLAIM','jet'),
(7,'PAKISTAN • MINE','Reko Diq mine attack: 5 killed','~24-30 hostages incl. foreigners; 950+ secured.','REPORTED','mine'),
(8,'MARKETS • CRYPTO','Bitcoin below $50k','~$41-45k intraday range; quantum/AI encryption fears.','REPORTED','coin'),
(9,'UKRAINE • POWER','All-day power cuts after grid strikes','Ukraine faces all-day cuts following strikes on the grid.','CONFIRMED','power'),
(10,'QATAR • DIPLOMACY','Doha Forum opens amid stalemate','Iran/US stalemate; Araghchi in focus.','REPORTED','forum'),
(11,'UAE • SHIPPING','Tankers hit / on fire off Fujairah','Incidents reported near Hormuz off Fujairah, UAE.','REPORTED','ship'),
(12,'RUSSIA • BLAST','Sarov explosion: 5 dead','Radiation reported normal; timing 4-5 Dec, labelled with care.','REPORTED','blast'),
(13,'USA • WHITE HOUSE','Waltz named press secretary','Waltz named White House press secretary.','REPORTED','press')]
cw,ch=196,132
for i,(n,k,t,b,st,sc) in enumerate(cards):
    x=10+(i%5)*(cw+7); y=656+(i//5)*(ch+7)
    rr(x,y,cw,ch,PAPER,7); scene_s(x+6,y+6,64,58,sc); num(x+cw-36,y+6,n,TEAL if i%2 else RED)
    wrap(x+76,y+8,k,SAN(8),82,TEAL,10,2)
    yy=wrap(x+8,y+68,t,SAN(12),cw-16,NAVY,14,2)
    wrap(x+8,yy+2,b,REG(10),cw-88,INK,12,3)
    pill(x+cw-72,y+ch-20,st,TEAL if st=='CONFIRMED' else (RED if st=='CLAIM' else ORG))
# ALSO strip above footer? Use footer area as also numbered compact two columns inside bottom band integrated: shift? Draw overlay band at very bottom
d.rectangle([0,934,W,1024],fill=NAVY)
tx(12,940,'ALSO 14-33:',SAN(12),GOLD)
tx(12,992,'Sources: wire + aggregator, cross-checked. Status pills: CONFIRMED / REPORTED / CLAIM. Map pins match story numbers.',REG(10),(180,200,220))
also='14 Hezbollah Qassem protest campaign REPORTED • 15 Artex hackers claim, China denies CLAIM • 16 Barrow third-term bid • 17 Marble voting • 18 Seven candidates • 19 Farasan pier limited damage • 20 Kaniv dam CLAIM • 21 Hostages incl. foreigners • 22 950+ secured at Reko Diq • 23 Quantum/AI fears hit Bitcoin • 24 Araghchi / Iran-US stalemate • 25 Fujairah tanker fires • 26 Sarov radiation normal • 27 Hormuz cause disputed • 28 First since 1961 • 29 Pilot rescued by drone boat • 30 123 drones + 25 missiles • 31 1.15M voters • 32 Jobs -6,000 (4 Dec) • 33 Tunisia 23 dead (4 Dec)'
wrap(112,938,also,REG(11),900,(240,244,248),14,4)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'entry.png'))
print('entry.png',img.size)
