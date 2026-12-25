from weasyprint import HTML
B="#0B4F8A"; 
slides=[]
def s(title, body, kind="list", img=None):
    slides.append((title,body,kind,img))
s("حفاظت از سامانه‌ها و داده‌های سازمانی", "", "title")
s("دو سیستم، دو نقش", ["سیستم سازمانی: متصل به شبکه سازمان","سیستم خودتان: مستقل","سیستم خودتان: مسئولیت مستقیم","فناوری اطلاعات: نظارت"], "list", "s2.jpg")
s("بدون اینترنت، خطر از کجاست؟", ["فلش و حافظه آلوده","نرم‌افزار غیرمجاز یا کرک‌شده","وصل کردن گوشی و تجهیز شخصی","رمز ضعیف یا مشترک","دسترسی افراد متفرقه به سیستم"], "list", "s3.jpg")
s("پادویش: الزام سازمان پدافند غیرعامل", ["فقط پادویش","بدون آنتی‌ویروس دیگر","همیشه فعال و به‌روز"], "big", "s4.jpg")
s("پادویش روی سیستم خودتان", ["نصب پادویش، حذف بقیه","حفاظت لحظه‌ای روشن","به‌روزرسانی طبق روال IT","اسکن هر فلش قبل از باز کردن","گزارش هشدار به IT"])
s("نکات امنیتی سیستم خودتان", ["رمز قوی و قفل سیستم","فقط فلش سازمانی و اسکن‌شده","گوشی را به سیستم وصل نکنید","نرم‌افزار فقط با مجوز IT","پشتیبان از فایل‌های مهم"], "list", "s6.jpg")
s("مودم ایستگاه: ری‌استارت دوره‌ای", ["هر چند روز یک‌بار ری‌استارت","خاموش، ۳۰ ثانیه صبر، روشن","در زمانی که ارسال داده مختل نشود","تنظیمات فقط با هماهنگی IT","قطعی یا رفتار غیرعادی: گزارش"], "list", "s7.jpg")
s("نظارت: پورت‌های سیستم همکاران", ["پورت‌های USB و شبکه بلااستفاده: بسته","باز کردن پورت فقط با مجوز IT","پورت باز دیدید: گزارش به IT"], "big")
s("حفاظت از داده‌ها", ["رعایت طبقه‌بندی","انتقال فایل فقط از مسیر مجاز","پشتیبان جدا از سیستم اصلی","حداقل دسترسی"])
s("هنگام حادثه", ["قطع از شبکه","خاموش نکردن، دستکاری نکردن","تماس با IT","تغییر رمز از سیستم سالم","ثبت زمان و نشانه‌ها"], "steps")
s("چک‌لیست", [("سیستم خودم","نظارت بر فناوری اطلاعات"),("پادویش نصب، فعال و به‌روز","پادویش روی همه سیستم‌ها"),("بدون آنتی‌ویروس دیگر","نرم‌افزار فقط با مجوز"),("فلش فقط سازمانی و اسکن‌شده","پورت باز در سیستم همکاران: گزارش"),("ری‌استارت دوره‌ای مودم ایستگاه","ثبت و پیگیری حوادث")], "table")
s("جمع‌بندی", ["فقط پادویش؛ فعال و به‌روز","فلش: فقط سازمانی و اسکن‌شده","مودم ایستگاه: ری‌استارت دوره‌ای","پورت باز دیدید: گزارش"], "end", "s10.jpg")
fa=str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")
css=f"""@font-face{{font-family:V;src:url(file:///home/sandbox/.fonts/Vazirmatn-Regular.ttf)}}
@font-face{{font-family:V;font-weight:bold;src:url(file:///home/sandbox/.fonts/Vazirmatn-Bold.ttf)}}
@page{{size:338.67mm 190.5mm;margin:0}}
body{{margin:0;font-family:V;direction:rtl;color:#1F2A37}}
.sl{{width:338.67mm;height:190.5mm;position:relative;page-break-after:always;background:#fff;overflow:hidden}}
.bar{{position:absolute;top:0;right:0;width:12mm;height:100%;background:{B}}}
.hd{{position:absolute;top:18mm;right:30mm;left:25mm;font-size:30pt;font-weight:bold;color:{B};border-bottom:1.2mm solid #D5DEE8;padding-bottom:5mm}}
.ct{{position:absolute;top:58mm;right:30mm;left:25mm}}
ul{{list-style:none;margin:0;padding:0}}
li{{font-size:21pt;margin:0 0 6mm 0;padding-right:11mm;position:relative}}
li:before{{content:"";position:absolute;right:0;top:4.2mm;width:4.5mm;height:4.5mm;background:{B};border-radius:1mm}}
.ft{{position:absolute;bottom:8mm;left:25mm;font-size:11pt;color:#7A8796;}}
.pn{{position:absolute;bottom:8mm;right:30mm;font-size:12pt;color:#7A8796}}
.title{{background:{B};color:#fff}}
.title h1{{position:absolute;top:52mm;right:30mm;left:30mm;font-size:40pt;margin:0;line-height:1.4}}
.title .sub{{position:absolute;top:100mm;right:30mm;font-size:20pt;color:#C9DCF0}}
.title .meta{{position:absolute;bottom:22mm;right:30mm;font-size:16pt;line-height:2;color:#E6EEF7}}
.title .strip{{position:absolute;bottom:0;left:0;right:0;height:6mm;background:#8FA3B8}}
.box{{display:inline-block;width:46%;vertical-align:top;background:#F1F5F9;border-top:2mm solid {B};padding:7mm;box-sizing:border-box;margin-left:3%;height:90mm}}
.box h3{{margin:0 0 5mm 0;font-size:20pt;color:{B}}}
.box p{{font-size:18pt;margin:0 0 4mm 0}}
.big li{{font-size:28pt;margin-bottom:9mm}}
.steps{{display:flex;gap:5mm}}
.st{{flex:1;background:#F1F5F9;border-top:2mm solid {B};padding:6mm 4mm;text-align:center;height:62mm;box-sizing:border-box}}
.st .n{{display:block;text-align:center;margin:0 auto 5mm;width:14mm;height:14mm;border-radius:7mm;background:{B};color:#fff;font-size:18pt;font-weight:bold;line-height:14mm}}
.st .t{{font-size:16pt;font-weight:bold}}
table{{width:100%;border-collapse:collapse;font-size:17pt}}
th{{background:{B};color:#fff;padding:4mm;text-align:right}}
td{{padding:3.6mm 4mm;border-bottom:0.4mm solid #D5DEE8}}
tr:nth-child(even) td{{background:#F5F8FB}}
.q{{position:absolute;bottom:26mm;right:30mm;left:25mm;background:{B};color:#fff;font-size:24pt;font-weight:bold;padding:6mm 10mm;text-align:center}}
.ph{{position:absolute;top:0;left:0;width:40%;height:100%;background-size:cover;background-position:center}}
.wi .hd,.wi .ct,.wi .q{{left:calc(40% + 14mm)}}
.wi .ft{{left:calc(40% + 14mm)}}
.cr{{position:absolute;bottom:15mm;left:calc(40% + 14mm);font-size:9pt;color:#7A8796}}
.title .tbg{{position:absolute;inset:0;background:url(t.jpg) center/cover}}
.title .tov{{position:absolute;inset:0;background:linear-gradient(270deg,rgba(11,79,138,.97) 45%,rgba(11,79,138,.55))}}
.title h1,.title .sub,.title .meta{{z-index:2}}
"""
h=["<html><head><meta charset=utf-8><style>"+css+"</style></head><body>"]
n=len(slides)
for i,(t,b,k,im) in enumerate(slides,1):
    if k=="title":
        h.append(f"<div class='sl title'><div class=tbg></div><div class=tov></div><h1>{t}</h1><div class=sub>ویژه مسئولین حراست</div><div class=meta>ارائه‌دهنده: ……………………<br>واحد فناوری اطلاعات<br>تاریخ: ……………………</div><div class=strip></div></div>");continue
    w=" wi" if im else ""
    h.append(f"<div class='sl{w}'><div class=bar></div>"+(f"<div class=ph style='background-image:url({im})'></div>" if im else "")+f"<div class=hd>{t}</div><div class=ct>")
    if k=="two":
        h.append(f"<div class=box><h3>سیستم خودتان</h3><p>مستقل</p><p><b>مسئولیت مستقیم شما</b></p></div><div class=box><h3>سیستم سازمانی</h3><p>متصل به شبکه سازمان</p><p><b>فناوری اطلاعات: نظارت</b></p></div>")
    elif k=="steps":
        h.append("<div class=steps>"+"".join(f"<div class=st><div class=n>{str(j).translate(fa)}</div><div class=t>{x}</div></div>" for j,x in enumerate(b,1))+"</div>")
    elif k=="table":
        h.append("<table><tr><th>"+b[0][0]+"</th><th>"+b[0][1]+"</th></tr>"+"".join(f"<tr><td>{a}</td><td>{c}</td></tr>" for a,c in b[1:])+"</table>")
    else:
        cls=" class=big" if k=="big" else ""
        h.append(f"<ul{cls}>"+"".join(f"<li>{x}</li>" for x in b)+"</ul>")
    h.append("</div>")
    if k=="end": h.append("<div class=q>اگر سوالی دارید مطرح کنید</div><div class=cr>منابع تصاویر: Unsplash.com (مجوز استفاده رایگان Unsplash)</div>")
    h.append(f"<div class=ft>واحد فناوری اطلاعات</div><div class=pn>{str(i).translate(fa)} از {str(n).translate(fa)}</div></div>")
h.append("</body></html>")
open("deck.html","w").write("".join(h))
HTML("deck.html",base_url=".").write_pdf("ارائه-امنیت-حراست.pdf")
