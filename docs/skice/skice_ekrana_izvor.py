from PIL import Image, ImageDraw, ImageFont
S=2
F="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def f(sz,b=False): return ImageFont.truetype(FB if b else F, sz*S)
DARK=(40,40,40); GRAY=(110,110,110); LG=(150,150,150); HEAD=(224,224,224)
def canvas(h):
    im=Image.new("RGB",(1000*S,h*S),"white"); return im, ImageDraw.Draw(im)
def R(d,x1,y1,x2,y2,fill=None,w=2,outline=DARK):
    d.rectangle([x1*S,y1*S,x2*S,y2*S],fill=fill,outline=outline,width=w*S)
def T(d,x,y,s,sz,b=False,c=DARK,anchor="la"):
    d.text((x*S,y*S),s,font=f(sz,b),fill=c,anchor=anchor)
def L(d,x1,y1,x2,y2,c=LG,w=2):
    d.line([x1*S,y1*S,x2*S,y2*S],fill=c,width=w*S)
def dashed(d,x1,y1,x2,y2,dash=8,gap=5):
    for (a,b,c,e) in [(x1,y1,x2,y1),(x1,y2,x2,y2),(x1,y1,x1,y2),(x2,y1,x2,y2)]:
        if b==e:
            x=a
            while x<c: L(d,x,b,min(x+dash,c),b,DARK,2); x+=dash+gap
        else:
            y=b
            while y<e: L(d,a,y,a,min(y+dash,e),DARK,2); y+=dash+gap
def frame(d,h,title):
    R(d,31,31,759,h-31,w=3)
    R(d,31,31,759,89,fill=HEAD,w=3)
    T(d,50,62,title,23,True,anchor="lm")
    T(d,731,61,"Učenik: Marko Petrović",14,c=GRAY,anchor="rm")
def frlabel(d,y,x1,s):
    L(d,x1,y,800,y); T(d,808,y,s,14,True,c=GRAY,anchor="lm")
def combo(d,x1,y1,x2,y2,s):
    R(d,x1,y1,x2,y2); T(d,x1+15,(y1+y2)/2,s,16,anchor="lm")
    cx=x2-22; cy=(y1+y2)/2
    d.polygon([((cx-8)*S,(cy-6)*S),((cx+8)*S,(cy-6)*S),(cx*S,(cy+7)*S)],fill=DARK)

# ---- Slika 1
H=790; im,d=canvas(H); frame(d,H,"Nova prijava kvara")
T(d,60,139,"Kabinet *",17,anchor="lm"); combo(d,220,120,560,160,"Kabinet 12")
T(d,60,199,"Računar *",17,anchor="lm"); combo(d,220,180,560,220,"ID 1207")
T(d,220,236,"Računar se bira iz liste, pa se prijava može poslati sa bilo kog uređaja.",12.5,c=GRAY)
frlabel(d,170,760,"FR-01")
dashed(d,60,265,731,420)
T(d,80,288,"⚠  Za ovaj računar postoje otvorene prijave:",15.5,True,anchor="lm")
T(d,100,320,"•  Status: U radu    Opis: „Ne radi monitor“",15,anchor="lm")
T(d,100,348,"•  Status: Nova      Opis: „Zvuk ne radi“",15,anchor="lm")
T(d,80,384,"Ako je vaš kvar drugačiji, možete poslati novu prijavu.",14,c=GRAY,anchor="lm")
frlabel(d,342,732,"FR-03")
T(d,60,455,"Opis kvara *",17,anchor="lm")
R(d,60,475,730,595); T(d,75,486,"Računar se ne pali, ventilator radi ali ekran je crn.",15,c=LG)
T(d,60,612,"* obavezno polje — ako nije popunjeno, prikazuje se poruka uz to polje",13.5,c=GRAY,anchor="lm")
frlabel(d,612,730,"FR-02")
R(d,470,655,730,705,fill=HEAD,w=3); T(d,600,680,"Pošalji prijavu",17,True,anchor="mm")
im.save("Slika_1_Nova_prijava_kvara.png")

# ---- Slika 2
H=680; im,d=canvas(H); frame(d,H,"Moje prijave")
R(d,560,110,730,150,fill=HEAD); T(d,645,130,"+ Nova prijava",15.5,True,anchor="mm")
cols=[("ID",70),("Datum",120),("Kabinet",110),("Računar",95),("Opis",165),("Status",110)]
rows=[("1051","17.11.2026.","Kabinet 12","ID 1207","Ne radi monitor","U radu"),
      ("1043","10.11.2026.","Kabinet 5","ID 0512","Nema interneta","Zatvorena"),
      ("1038","03.11.2026.","Kabinet 12","ID 1203","Ne radi miš","Odbijena")]
x0=60; y=175; rh=[40,50,50,50]
xs=[x0]
for _,w in cols: xs.append(xs[-1]+w)
R(d,x0,y,xs[-1],y+rh[0],fill=HEAD,w=2)
for i,(n,_) in enumerate(cols): T(d,xs[i]+9,y+20,n,15.5,True,anchor="lm")
yy=y+rh[0]
for r in rows:
    L(d,x0,yy+50,xs[-1],yy+50,DARK,2)
    for i,v in enumerate(r): T(d,xs[i]+9,yy+25,v,14.5,bold:=(i==5),anchor="lm")
    yy+=50
for xv in xs[1:-1]: L(d,xv,y,xv,yy,DARK,2)
R(d,x0,y,xs[-1],yy,w=2)
frlabel(d,262,xs[-1],"FR-04")
dashed(d,60,385,731,478)
T(d,80,411,"Prijava br. 1038 od 03.11.2026. je odbijena",16,True,anchor="lm")
T(d,80,443,"Razlog: „Duplikat prijave br. 1036.“",16,anchor="lm")
frlabel(d,431,732,"FR-05")
T(d,60,508,"Učenik vidi samo prijave koje je sam poslao.",14,c=GRAY,anchor="lm")
dashed(d,60,540,731,610)
T(d,80,562,"Prazna lista (učenik još nema prijava):",14,True,c=GRAY,anchor="lm")
T(d,80,588,"„Nemaš poslatih prijava.“  i dugme + Nova prijava",15,anchor="lm")
frlabel(d,575,732,"FR-04")
im.save("Slika_2_Moje_prijave.png")
print("ok")
