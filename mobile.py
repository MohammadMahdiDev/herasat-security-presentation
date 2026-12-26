import base64, io
from PIL import Image
fa=str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")
def b64f(p): return base64.b64encode(open(p,"rb").read()).decode()
def img(p):
    im=Image.open(p).convert("RGB"); im.thumbnail((900,900)); b=io.BytesIO(); im.save(b,"JPEG",quality=72)
    return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
UNIT="واحد حفاظت فناوری اطلاعات دفتر مرکزی"
S=[
("بدون اینترنت، خطر از کجاست؟","s3.jpg","list",["فلش و حافظه آلوده","نرم‌افزار غیرمجاز یا کرک‌شده","وصل کردن گوشی و تجهیز شخصی","رمز ضعیف یا مشترک","دسترسی افراد متفرقه به سیستم"]),
("پادویش: الزام سازمان پدافند غیرعامل","s4.jpg","list",["فقط پادویش","بدون آنتی‌ویروس دیگر","همیشه فعال و به‌روز"]),
("پادویش روی سیستم خودتان",None,"list",["نصب پادویش، حذف بقیه","حفاظت لحظه‌ای روشن","به‌روزرسانی طبق روال IT","اسکن هر فلش قبل از باز کردن","گزارش هشدار به IT"]),
("نکات امنیتی سیستم خودتان","s6.jpg","list",["رمز قوی و قفل سیستم","فقط فلش سازمانی و اسکن‌شده","گوشی را به سیستم وصل نکنید","نرم‌افزار فقط با مجوز IT","پشتیبان از فایل‌های مهم"]),
("نظارت: پورت‌های سیستم همکاران",None,"list",["پورت‌های USB و شبکه بلااستفاده: بسته","باز کردن پورت فقط با مجوز IT","پورت باز دیدید: گزارش به IT"]),
("حفاظت از داده‌ها",None,"grid",[("طبقه‌بندی","رعایت سطح طبقه‌بندی اسناد"),("انتقال","فقط از مسیر مجاز"),("پشتیبان","جدا از سیستم اصلی"),("دسترسی","حداقل دسترسی لازم")]),
("هنگام حادثه",None,"steps",["قطع از شبکه","خاموش نکردن، دستکاری نکردن","تماس با IT","تغییر رمز از سیستم سالم","ثبت زمان و نشانه‌ها"]),
("چک‌لیست",None,"check",[("سیستم خودم",["پادویش نصب، فعال و به‌روز","بدون آنتی‌ویروس دیگر","فلش فقط سازمانی و اسکن‌شده","رمز قوی و قفل سیستم"]),("نظارت بر فناوری اطلاعات",["پادویش روی همه سیستم‌ها","نرم‌افزار فقط با مجوز","پورت باز در سیستم همکاران: گزارش","ثبت و پیگیری حوادث"])]),
("جمع‌بندی","s10.jpg","end",["فقط پادویش؛ فعال و به‌روز","فلش: فقط سازمانی و اسکن‌شده","پورت باز دیدید: گزارش"]),
]
N=len(S)+1
css=f"""@font-face{{font-family:V;src:url(data:font/ttf;base64,{b64f('fonts/Vazirmatn-Regular.ttf')})}}
@font-face{{font-family:V;font-weight:bold;src:url(data:font/ttf;base64,{b64f('fonts/Vazirmatn-Bold.ttf')})}}
*{{box-sizing:border-box}}body{{margin:0;background:#060B17;font-family:V,Tahoma,sans-serif;direction:rtl;color:#F1F5F9}}
.wrap{{scroll-snap-type:y mandatory;height:100vh;overflow-y:auto}}
.sl{{scroll-snap-align:start;min-height:100vh;padding:28px 20px 56px;position:relative;overflow:hidden;background:#0A1122;border-bottom:1px solid #1A2745}}
.sl:before{{content:"";position:absolute;top:-90px;left:-70px;width:240px;height:240px;border-radius:50%;background:#6366F1;opacity:.16;filter:blur(30px)}}
.ph{{height:170px;margin:-28px -20px 22px;background-size:cover;background-position:center;position:relative}}
.ph:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,17,34,.1),#0A1122)}}
.ln{{width:46px;height:4px;background:#22D3EE;border-radius:2px;margin-bottom:12px}}
h2{{font-size:25px;margin:0 0 22px;line-height:1.5}}
.c{{display:flex;align-items:center;gap:14px;background:#131D35;border-radius:14px;padding:14px 16px;margin-bottom:11px;border-right:4px solid #22D3EE;font-size:17px;line-height:1.6}}
.n{{flex:none;width:32px;height:32px;border-radius:50%;background:#1A2745;color:#22D3EE;font-weight:bold;display:flex;align-items:center;justify-content:center}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:11px}}.g div{{background:#131D35;border-radius:14px;padding:16px}}
.g b{{display:block;font-size:19px;margin:10px 0 6px}}.g span{{color:#94A3B8;font-size:15px}}.g i{{display:block;width:34px;height:4px;background:#22D3EE;border-radius:2px}}.g div:nth-child(even) i{{background:#6366F1}}
.st{{display:flex;align-items:center;gap:14px;background:#131D35;border-radius:14px;padding:14px 16px;margin-bottom:11px;font-size:17px;font-weight:bold}}
.st .n{{background:#22D3EE;color:#0A1122;width:38px;height:38px;font-size:18px}}
.hd{{border-radius:12px;padding:10px 16px;color:#0A1122;font-weight:bold;font-size:17px;margin:14px 0 9px}}
.ck{{display:flex;gap:12px;align-items:center;background:#131D35;border-radius:12px;padding:11px 14px;margin-bottom:8px;font-size:16px}}
.ck i{{flex:none;width:22px;height:22px;border-radius:6px;color:#0A1122;font-style:normal;font-weight:bold;display:flex;align-items:center;justify-content:center;font-size:13px}}
.q{{margin-top:22px;border-radius:16px;padding:20px;text-align:center;font-weight:bold;font-size:21px;background:linear-gradient(90deg,#22D3EE,#6366F1)}}
.cr{{color:#94A3B8;font-size:11px;margin-top:14px}}
.ft{{position:absolute;bottom:18px;right:20px;left:20px;display:flex;justify-content:space-between;font-size:12px;color:#94A3B8}}.ft b{{color:#22D3EE}}
.t{{display:flex;flex-direction:column;justify-content:flex-end;background-size:cover;background-position:center}}
.t:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,17,34,.35),rgba(10,17,34,.97) 60%)}}
.t>*{{position:relative;z-index:1}}.t small{{color:#22D3EE;font-weight:bold;font-size:15px}}.t h1{{font-size:29px;margin:8px 0 14px;line-height:1.5}}.t p{{color:#94A3B8;margin:0 0 30px}}
.bar{{position:absolute;bottom:0;left:0;right:0;height:6px;background:#22D3EE;z-index:1}}"""
h=[f"<!doctype html><html lang=fa><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>ارائه امنیت</title><style>{css}</style></head><body><div class=wrap>"]
h.append(f"<section class='sl t' style=\"background-image:url({img('t.jpg')})\"><div class=ln></div><small>ارائه‌دهنده</small><h1>{UNIT}</h1><p>تاریخ: ……………………</p><div class=bar></div></section>")
for i,(t,im,k,b) in enumerate(S,2):
    h.append("<section class=sl>"+(f"<div class=ph style=\"background-image:url({img(im)})\"></div>" if im else "")+f"<div class=ln></div><h2>{t}</h2>")
    if k in("list","end"):
        h+= [f"<div class=c><span class=n>{str(j).translate(fa)}</span>{x}</div>" for j,x in enumerate(b,1)]
        if t.startswith("پادویش:"): h.append("<div class=cr>طبق ابلاغیه سازمان پدافند غیرعامل، شماره …… مورخ ……</div>")
    elif k=="grid":
        h.append("<div class=g>"+"".join(f"<div><i></i><b>{a}</b><span>{c}</span></div>" for a,c in b)+"</div>")
    elif k=="steps":
        h+= [f"<div class=st><span class=n>{str(j).translate(fa)}</span>{x}</div>" for j,x in enumerate(b,1)]
    elif k=="check":
        for (hd,rows),col in zip(b,("#22D3EE","#818CF8")):
            h.append(f"<div class=hd style='background:{col}'>{hd}</div>"+"".join(f"<div class=ck><i style='background:{col}'>✓</i>{r}</div>" for r in rows))
    if k=="end": h.append("<div class=q>اگر سوالی دارید مطرح کنید</div><div class=cr>منابع تصاویر: Unsplash.com</div>")
    h.append(f"<div class=ft><span>{UNIT}</span><b>{str(i).translate(fa)} / {str(N).translate(fa)}</b></div></section>")
h.append("</div></body></html>")
open("ارائه-امنیت-حراست-موبایل.html","w").write("".join(h)); print("ok")
