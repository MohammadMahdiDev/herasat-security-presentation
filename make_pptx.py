from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from PIL import Image
from lxml import etree

BG=RGBColor(0x0A,0x11,0x22); CARD=RGBColor(0x13,0x1D,0x35); CARD2=RGBColor(0x1A,0x27,0x45)
ACC=RGBColor(0x22,0xD3,0xEE); ACC2=RGBColor(0x63,0x66,0xF1); WH=RGBColor(0xF1,0xF5,0xF9); MU=RGBColor(0x94,0xA3,0xB8)
F="Vazirmatn"; fa=str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")
UNIT="واحد حفاظت فناوری اطلاعات دفتر مرکزی"
p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5)
W,H=13.333,7.5

def rect(s,x,y,w,h,col,shape=MSO_SHAPE.RECTANGLE,alpha=None):
    r=s.shapes.add_shape(shape,Inches(x),Inches(y),Inches(w),Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb=col; r.line.fill.background(); r.shadow.inherit=False
    if shape==MSO_SHAPE.ROUNDED_RECTANGLE: r.adjustments[0]=0.18
    if alpha is not None:
        sf=r.fill._xPr.find(qn('a:solidFill'))[0]
        a=etree.SubElement(sf,qn('a:alpha')); a.set('val',str(int(alpha*1000)))
    return r

def grad(r,c1,a1,c2,a2,ang):
    spPr=r.fill._xPr
    for e in list(spPr):
        if e.tag in (qn('a:solidFill'),qn('a:noFill'),qn('a:gradFill')): spPr.remove(e)
    g=etree.Element(qn('a:gradFill')); gl=etree.SubElement(g,qn('a:gsLst'))
    for pos,c,a in ((0,c1,a1),(100000,c2,a2)):
        gs=etree.SubElement(gl,qn('a:gs')); gs.set('pos',str(pos))
        cl=etree.SubElement(gs,qn('a:srgbClr')); cl.set('val',str(c))
        al=etree.SubElement(cl,qn('a:alpha')); al.set('val',str(a*1000))
    lin=etree.SubElement(g,qn('a:lin')); lin.set('ang',str(ang*60000)); lin.set('scaled','0')
    prst=spPr.find(qn('a:prstGeom')); prst.addnext(g)

def text(s,x,y,w,h,t,size,col=WH,bold=False,align=PP_ALIGN.RIGHT,anchor=MSO_ANCHOR.TOP):
    tb=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); tf=tb.text_frame; tf.word_wrap=True
    tf.vertical_anchor=anchor
    for m in ('margin_left','margin_right','margin_top','margin_bottom'): setattr(tf,m,0)
    lines=t if isinstance(t,list) else [t]
    for i,l in enumerate(lines):
        para=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        para.alignment=align; para._pPr.set('rtl','1')
        r=para.add_run(); r.text=l; f=r.font; f.size=Pt(size); f.bold=bold; f.color.rgb=col; f.name=F
        rPr=r._r.get_or_add_rPr()
        for tag in ('a:cs',):
            e=etree.SubElement(rPr,qn(tag)); e.set('typeface',F)
        rPr.set('lang','fa-IR')
    return tb

def pic(s,img,x,y,w,h):
    im=Image.open(img); iw,ih=im.size; tr=w/h; ir=iw/ih
    pc=s.shapes.add_picture(img,Inches(x),Inches(y),Inches(w),Inches(h))
    if ir>tr: c=(1-tr/ir)/2; pc.crop_left=c; pc.crop_right=c
    else: c=(1-ir/tr)/2; pc.crop_top=c; pc.crop_bottom=c
    return pc

def base(i,n,title,img=None):
    s=p.slides.add_slide(p.slide_layouts[6])
    s.background.fill.solid(); s.background.fill.fore_color.rgb=BG
    right=W-0.7; left=0.7
    if img:
        pic(s,img,0,0,4.9,H)
        g=rect(s,0,0,4.9,H,BG); grad(g,BG,0,BG,100,0)
        left=5.2
    # glow blob
    b=rect(s,W-3.2,-1.6,4.2,3.2,ACC2,MSO_SHAPE.OVAL,alpha=14)
    rect(s,W-0.7-0.9,0.62,0.9,0.07,ACC)
    text(s,left,0.85,right-left,1.0,title,32,WH,True)
    text(s,left,H-0.6,4.5,0.3,UNIT,11,MU,align=PP_ALIGN.LEFT)
    text(s,right-1.5,H-0.6,1.5,0.3,f"{str(i).translate(fa)} / {str(n).translate(fa)}",11,ACC)
    return s,left,right

def cards(s,left,right,items,top=2.25,big=False):
    n=len(items); gap=0.18; avail=H-1.05-top
    hh=min(1.0 if big else 0.82,(avail-gap*(n-1))/n)
    for j,it in enumerate(items):
        y=top+j*(hh+gap)
        rect(s,left,y,right-left,hh,CARD,MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s,right-0.08,y+0.15,0.08,hh-0.3,ACC)
        c=rect(s,right-0.75,y+(hh-0.46)/2,0.46,0.46,CARD2,MSO_SHAPE.OVAL)
        text(s,right-0.75,y+(hh-0.46)/2,0.46,0.46,str(j+1).translate(fa),15,ACC,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
        text(s,left+0.3,y,right-left-1.25,hh,it,26 if big else 20,WH,big,anchor=MSO_ANCHOR.MIDDLE)

def notes(s,t): s.notes_slide.notes_text_frame.text=t

N=10
# 1 title
s=p.slides.add_slide(p.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=BG
pic(s,"t.jpg",0,0,W,H)
g=rect(s,0,0,W,H,BG); grad(g,BG,35,BG,97,0)
rect(s,W-4.5,-2,6,5,ACC2,MSO_SHAPE.OVAL,alpha=18)
rect(s,W-0.9-1.2,2.75,1.2,0.08,ACC)
text(s,W-8.9,3.05,8,0.5,"ارائه‌دهنده",16,ACC,True)
text(s,W-8.9,3.55,8,1.2,UNIT,34,WH,True)
text(s,W-8.9,4.85,8,0.5,"تاریخ: ……………………",18,MU)
rect(s,0,H-0.12,W,0.12,ACC)
notes(s,"معرفی و هدف جلسه: یادآوری الزامات امنیتی سیستم‌ها و نقش نظارتی همکاران حراست.")

# 2
s,l,r=base(2,N,"بدون اینترنت، خطر از کجاست؟","s3.jpg")
cards(s,l,r,["فلش و حافظه آلوده","نرم‌افزار غیرمجاز یا کرک‌شده","وصل کردن گوشی و تجهیز شخصی","رمز ضعیف یا مشترک","دسترسی افراد متفرقه به سیستم"])
notes(s,"سیستم‌ها به اینترنت وصل نیستند، پس تهدید اصلی از راه حافظه‌های جانبی، نرم‌افزارهای غیرمجاز و تجهیزات شخصی وارد می‌شود. ایزوله بودن شبکه یعنی یک آلودگی می‌تواند بی‌صدا پخش شود.")

# 3
s,l,r=base(3,N,"پادویش: الزام سازمان پدافند غیرعامل","s4.jpg")
cards(s,l,r,["فقط پادویش","بدون آنتی‌ویروس دیگر","همیشه فعال و به‌روز"],top=2.4,big=True)
text(s,l,H-1.35,r-l,0.4,"طبق ابلاغیه سازمان پدافند غیرعامل، شماره …… مورخ ……",13,MU)
notes(s,"طبق ابلاغیه سازمان پدافند غیرعامل، تنها آنتی‌ویروس مجاز روی سیستم‌های سازمان پادویش است. نصب هم‌زمان آنتی‌ویروس دیگر هم مجاز نیست و باعث تداخل می‌شود.")

# 4
s,l,r=base(4,N,"پادویش روی سیستم خودتان")
cards(s,l,r,["نصب پادویش، حذف بقیه","حفاظت لحظه‌ای روشن","به‌روزرسانی طبق روال IT","اسکن هر فلش قبل از باز کردن","گزارش هشدار به IT"])
notes(s,"سیستم خودتان مسئولیت مستقیم شماست. اگر آنتی‌ویروس دیگری نصب است حذف شود، حفاظت لحظه‌ای خاموش نشود و هر هشدار به IT گزارش شود.")

# 5
s,l,r=base(5,N,"نکات امنیتی سیستم خودتان","s6.jpg")
cards(s,l,r,["رمز قوی و قفل سیستم","فقط فلش سازمانی و اسکن‌شده","گوشی را به سیستم وصل نکنید","نرم‌افزار فقط با مجوز IT","پشتیبان از فایل‌های مهم"])
notes(s,"هنگام ترک میز، سیستم را قفل کنید (Win+L). گوشی حتی برای شارژ به سیستم وصل نشود. هر نرم‌افزار جدید فقط با مجوز IT نصب شود.")

# 6
s,l,r=base(6,N,"نظارت: پورت‌های سیستم همکاران")
cards(s,l,r,["پورت‌های USB و شبکه بلااستفاده: بسته","باز کردن پورت فقط با مجوز IT","پورت باز دیدید: گزارش به IT"],top=2.4,big=True)
notes(s,"نقش شما نظارتی است: پورت‌های بلااستفاده روی سیستم همکاران باید بسته باشند. در صورت مشاهده پورت باز، بدون دستکاری به IT گزارش دهید.")

# 7
s,l,r=base(7,N,"حفاظت از داده‌ها")
items=[("طبقه‌بندی","رعایت سطح طبقه‌بندی اسناد"),("انتقال","فقط از مسیر مجاز"),("پشتیبان","جدا از سیستم اصلی"),("دسترسی","حداقل دسترسی لازم")]
cw=(r-l-3*0.25)/4
for j,(a,b) in enumerate(items):
    x=r-(j+1)*cw-j*0.25
    rect(s,x,2.5,cw,3.4,CARD,MSO_SHAPE.ROUNDED_RECTANGLE)
    rect(s,x+0.35,2.85,0.9,0.07,ACC if j%2==0 else ACC2)
    text(s,x+0.3,3.15,cw-0.6,0.9,a,26,WH,True)
    text(s,x+0.3,4.15,cw-0.6,1.5,b,18,MU)
notes(s,"اسناد طبق طبقه‌بندی نگهداری شوند، انتقال فایل فقط از مسیر مجاز، پشتیبان جدا از سیستم اصلی و هر کاربر فقط به اندازه نیازش دسترسی داشته باشد.")

# 8 steps
s,l,r=base(8,N,"هنگام حادثه")
st=["قطع از شبکه","خاموش نکردن، دستکاری نکردن","تماس با IT","تغییر رمز از سیستم سالم","ثبت زمان و نشانه‌ها"]
cw=(r-l-4*0.2)/5
for j,a in enumerate(st):
    x=r-(j+1)*cw-j*0.2
    rect(s,x,2.6,cw,3.0,CARD,MSO_SHAPE.ROUNDED_RECTANGLE)
    rect(s,x+(cw-0.8)/2,2.95,0.8,0.8,ACC,MSO_SHAPE.OVAL)
    text(s,x+(cw-0.8)/2,2.95,0.8,0.8,str(j+1).translate(fa),24,BG,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
    text(s,x+0.2,4.0,cw-0.4,1.4,a,18,WH,True,PP_ALIGN.CENTER)
rect(s,l,6.0,r-l,0.05,CARD2)
notes(s,"در صورت مشکوک شدن به آلودگی: کابل شبکه جدا شود، سیستم خاموش یا دستکاری نشود تا شواهد حفظ شود، فوراً با IT تماس بگیرید و زمان و نشانه‌ها را یادداشت کنید.")

# 9 checklist
s,l,r=base(9,N,"چک‌لیست")
rows=[("پادویش نصب، فعال و به‌روز","پادویش روی همه سیستم‌ها"),("بدون آنتی‌ویروس دیگر","نرم‌افزار فقط با مجوز"),("فلش فقط سازمانی و اسکن‌شده","پورت باز در سیستم همکاران: گزارش"),("رمز قوی و قفل سیستم","ثبت و پیگیری حوادث")]
cw=(r-l-0.3)/2
for k,(hd,col) in enumerate((("سیستم خودم",ACC),("نظارت بر فناوری اطلاعات",ACC2))):
    x=r-(k+1)*cw-k*0.3
    rect(s,x,2.2,cw,0.7,col,MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s,x+0.3,2.2,cw-0.6,0.7,hd,20,BG,True,anchor=MSO_ANCHOR.MIDDLE)
    for j,rw in enumerate(rows):
        y=3.05+j*0.85
        rect(s,x,y,cw,0.72,CARD,MSO_SHAPE.ROUNDED_RECTANGLE)
        rect(s,x+cw-0.6,y+0.2,0.32,0.32,col,MSO_SHAPE.ROUNDED_RECTANGLE)
        text(s,x+cw-0.6,y+0.2,0.32,0.32,"✓",14,BG,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
        text(s,x+0.3,y,cw-1.1,0.72,rw[k],18,WH,anchor=MSO_ANCHOR.MIDDLE)
notes(s,"این چک‌لیست را می‌توانید در بازدیدهای دوره‌ای استفاده کنید.")

# 10 end
s,l,r=base(10,N,"جمع‌بندی","s10.jpg")
cards(s,l,r,["فقط پادویش؛ فعال و به‌روز","فلش: فقط سازمانی و اسکن‌شده","پورت باز دیدید: گزارش"],top=2.1)
q=rect(s,l,5.15,r-l,0.95,ACC,MSO_SHAPE.ROUNDED_RECTANGLE); grad(q,ACC,100,ACC2,100,0)
text(s,l,5.15,r-l,0.95,"اگر سوالی دارید مطرح کنید",26,WH,True,PP_ALIGN.CENTER,MSO_ANCHOR.MIDDLE)
text(s,l,6.3,r-l,0.3,"منابع تصاویر: Unsplash.com (مجوز استفاده رایگان Unsplash)",9,MU)
notes(s,"مرور سه پیام اصلی و پاسخ به سوالات.")

p.save("out/ارائه-امنیت-حراست.pptx")
print("ok")
