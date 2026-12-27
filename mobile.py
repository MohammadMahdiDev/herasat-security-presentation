import base64, io
from PIL import Image
fa=str.maketrans("0123456789","۰۱۲۳۴۵۶۷۸۹")
def b64f(p): return base64.b64encode(open(p,"rb").read()).decode()
def img(p):
    im=Image.open(p).convert("RGB"); im.thumbnail((900,900)); b=io.BytesIO(); im.save(b,"JPEG",quality=72)
    return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
UNIT="واحد حفاظت فناوری اطلاعات دفتر مرکزی"
S=[
("بدون اینترنت، خطر از کجاست؟","s3.jpg","list",["حافظه جانبی آلوده یا ناشناس","نرم‌افزار غیرمجاز یا کرک‌شده","اتصال تلفن همراه و تجهیزات شخصی","رمز ضعیف یا مشترک","دسترسی افراد غیرمجاز به سامانه‌ها"],
 "تصور رایج این است که چون رایانه به اینترنت وصل نیست، آلوده نمی‌شود. اما فلشی که یک بار در رایانه آلوده استفاده شده، با اتصال به رایانه سازمانی بدافزار را منتقل می‌کند و آلودگی بی‌صدا بین سیستم‌های بدون اینترنت هم جابه‌جا می‌شود. پس مهم‌ترین اصل، کنترل ورود و خروج تجهیزات و اطلاعات است."),
("پادویش: الزام سازمان پدافند غیرعامل","s4.jpg","list",["فقط پادویش","عدم نصب هم‌زمان آنتی‌ویروس دیگر"],
 "طبق الزام سازمان پدافند غیرعامل، تنها آنتی‌ویروس مجاز پادویش است. نصب هم‌زمان آنتی‌ویروس دیگر باعث تداخل و کاهش امنیت سیستم می‌شود."),
("پادویش روی سیستم خودتان",None,"list",["حذف آنتی‌ویروس دیگر: خودتان یا IT با اجازه شما","حفاظت لحظه‌ای همیشه روشن","فقط حافظه جانبی مجاز سازمانی","اسکن حافظه پیش از استفاده","گزارش هر هشدار به IT"],
 "سیستم خودتان مسئولیت مستقیم شماست. اگر آنتی‌ویروس دیگری نصب است، خودتان حذف کنید یا اجازه دهید IT انجام دهد؛ IT بدون اجازه شما به سیستمتان دسترسی ندارد. اسکن پادویش تضمین کامل نیست؛ حتی اگر هشداری نداد، مجاز بودن منبع حافظه و رعایت فرایند انتقال اطلاعات همچنان الزامی است."),
("نکات امنیتی سیستم خودتان","s6.jpg","list",["رمز قوی و قفل سیستم هنگام ترک میز","حافظه ناشناس یا شخصی ممنوع","اتصال تلفن همراه به رایانه ممنوع","نصب نرم‌افزار فقط مجاز و از منبع تأییدشده","نگهداری و پشتیبان فایل‌ها فقط در مسیر مصوب"],
 "هنگام ترک میز سیستم را قفل کنید (Win+L). تلفن همراه حتی برای شارژ به رایانه وصل نشود. فایل‌های کاری و نسخه پشتیبان فقط در مسیر مصوب سازمان نگهداری شوند، نه روی فلش یا هارد شخصی."),
("رمز عبور: چقدر زمان تا شکستن؟",None,"pw",[("نوع رمز","NTLM (ویندوز)","bcrypt"),("۸ رقم، فقط عدد","لحظه‌ای","۳ ساعت"),("۸ حرف کوچک","کمتر از ۱ ثانیه","۹ ماه"),("۸ نویسه ترکیبی","۲۸ دقیقه","۲ هزار سال"),("۱۲ نویسه ترکیبی","۱۳۰۰ سال","میلیاردها سال"),("کلمه، تکراری یا لو رفته","لحظه‌ای","حدود ۳ ثانیه")],
 "رمزها به‌صورت هش ذخیره می‌شوند و مهاجم هش را با حدس زدن می‌شکند. سرعت به الگوریتم بستگی دارد: NTLM که ویندوز برای رمز کاربران محلی استفاده می‌کند و MD5 سریع و بدون نمک هستند؛ یک کارت گرافیک RTX 5090 حدود ۳۴۰ میلیارد حدس NTLM و ۲۲۰ میلیارد حدس MD5 در ثانیه می‌زند. bcrypt عمداً کند و نمک‌دار است. اعداد جدول بدترین حالت جست‌وجوی کامل با یک کارت RTX 5090 است؛ ستون bcrypt با تنظیم cost 10. رمز ترکیبی یعنی حروف بزرگ و کوچک، عدد و نماد. اما اگر رمز کلمه معنادار، تکراری یا قبلاً لو رفته باشد، جدول کاربرد ندارد و در حد چند ثانیه شکسته می‌شود. منابع: بنچمارک hashcat منتشرشده در Tom's Hardware و BleepingComputer (آوریل ۲۰۲۶) و جدول رمز Hive Systems ۲۰۲۶."),
("رمز خوب چه شکلی است؟",None,"list",["حداقل ۱۲ نویسه؛ طول مهم‌تر از پیچیدگی","عبارت عبور: چند کلمه بی‌ربط با عدد و نماد","بدون نام، تاریخ تولد، کد ملی یا شماره تلفن","برای هر سامانه یک رمز جدا","رمز را جایی ننویسید و به کسی ندهید"],
 "بهترین روش، عبارت عبور است: چند کلمه بی‌ربط که برای خودتان قابل‌به‌خاطرسپاری است، به‌همراه عدد و نماد. مثلاً الگویی مثل Sib!Kooh7-Abr (فقط برای نمایش الگو؛ از خود این مثال استفاده نکنید). هر نویسه اضافه، زمان شکستن را چند ده برابر می‌کند. رمزهایی مثل 123456، نام فرزند یا تاریخ تولد در فهرست‌های آماده مهاجمان هستند و در چند ثانیه امتحان می‌شوند."),
("برخی از وظایف حفاظت فناوری اطلاعات مسئولین حراست",None,"list",["نظارت بر شناسنامه رایانه‌ای شبکه، سخت‌افزار و دسترسی‌ها","نظارت بر بستن پورت‌های فیزیکی و منطقی توسط IT","طبقه‌بندی و حفاظت اطلاعات دیجیتال"],
 "طبق شرح وظایف واحدهای حفاظت IT حراست‌ها در دستگاه‌های دولتی، این واحد سیاست‌گذار و ناظر است و اجرای فنی بر عهده واحد فناوری اطلاعات دستگاه است: تهیه و به‌روزرسانی شناسنامه رایانه‌ای، مسدود کردن پورت‌ها، نظارت بر نصب و توسعه شبکه، نظارت بر پشتیبان‌گیری و حضور در کمیته راهبردی امنیت اطلاعات. منبع: شرح وظایف حفاظت IT حراست دانشگاه‌ها و دستگاه‌های اجرایی (مثلاً حراست دانشگاه صنعتی اصفهان و دانشگاه علوم پزشکی تربت جام)."),
("نظارت: تجهیزات و درگاه‌ها",None,"list",["همه درگاه‌ها باید بسته باشند","اتصال تجهیزات جانبی غیرمجاز ممنوع","مشاهده اتصال یا تجهیز مشکوک: ثبت و گزارش به IT دفتر مرکزی"],
 "نقش حراست در سیستم سایر همکاران، مشاهده، ثبت و گزارش موارد مغایر است، نه تغییر تنظیمات. اگر تجهیز جانبی غیرمجاز یا اتصال مشکوکی دیدید، ثبت و به IT دفتر مرکزی گزارش کنید. همه درگاه‌ها باید بسته باشند و بررسی فنی آن‌ها با فناوری اطلاعات است."),
("حفاظت از داده‌ها",None,"grid",[("طبقه‌بندی","نگهداری اسناد متناسب با سطح محرمانگی"),("انتقال","جابه‌جایی اطلاعات فقط از مسیر مجاز"),("پشتیبان","نسخه پشتیبان امن و قابل‌بازیابی"),("دسترسی","دسترسی فقط به اطلاعات موردنیاز")],
 "مثال: کپی یک فایل سازمانی روی فلش شخصی، حتی بدون اینترنت، مصداق خروج غیرمجاز اطلاعات است. هر کاربر فقط به همان اطلاعاتی دسترسی داشته باشد که برای کارش لازم است."),
("هنگام رخداد امنیتی",None,"steps",["توقف کار با مشاهده نشانه مشکوک","از خاموش کردن یا دستکاری سیستم خودداری کنید","اطلاع فوری به دفتر مرکزی","قطع شبکه با هماهنگی دفتر مرکزی، توسط خودتان یا IT مورد تأیید","ثبت زمان، پیام هشدار و اقدامات"],
 "سناریو: همکاری فلش شخصی را وصل می‌کند و پادویش هشدار می‌دهد. نباید خودش فایل حذف کند، نرم‌افزار نصب کند یا تنظیمات را تغییر دهد. فوراً به دفتر مرکزی اطلاع می‌دهد و با هماهنگی دفتر مرکزی، خودش یا IT مورد تأیید، شبکه را قطع می‌کند تا آلودگی پخش نشود. سیستم خاموش نمی‌شود تا شواهد حفظ شود. اگر احتمال افشای رمز باشد، تغییر آن از یک سیستم سالم انجام می‌شود."),
("چک‌لیست",None,"check",[("مسئولیت مستقیم: سیستم خودم",["پادویش فعال و به‌روز","عدم نصب آنتی‌ویروس دیگر","فقط حافظه جانبی مجاز","رمز قوی و قفل سیستم"]),("نقش نظارتی: سیستم‌های تحت بازدید",["وجود پادویش روی سیستم‌ها","نبود نرم‌افزار غیرمجاز","مشاهده تجهیز یا اتصال مشکوک","ثبت مغایرت و ارجاع به IT"])],
 "این چک‌لیست ابزار بازدیدهای دوره‌ای است. در ستون نظارتی، منظور مشاهده و ثبت مغایرت است، نه ورود به تنظیمات سیستم؛ بررسی فنی با IT است."),
("جمع‌بندی","s10.jpg","end",["فقط پادویش؛ فعال و به‌روز","فقط حافظه جانبی مجاز سازمانی","مغایرت دیدید: ثبت و گزارش به IT"],
 "پیام اصلی: هر مسئول حراست در قبال سیستم خودش مسئولیت مستقیم دارد و در قبال سایر سیستم‌ها نقش نظارتی، شناسایی مغایرت و گزارش‌دهی."),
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
.nt{{margin-top:18px;background:#0E1730;border:1px solid #1A2745;border-radius:12px;padding:10px 14px;font-size:14px;line-height:1.9;color:#CBD5E1}}.nt summary{{color:#22D3EE;font-weight:bold;cursor:pointer}}
.pw{{width:100%;border-collapse:separate;border-spacing:0 7px;font-size:14px}}.pw th{{color:#22D3EE;text-align:right;padding:4px 8px;font-size:13px}}.pw td{{background:#131D35;padding:11px 8px}}.pw td:first-child{{border-radius:0 10px 10px 0;font-weight:bold}}.pw td:last-child{{border-radius:10px 0 0 10px}}.pw tr:last-child td{{color:#FCA5A5}}
.cr{{color:#94A3B8;font-size:11px;margin-top:14px}}
.ft{{position:absolute;bottom:18px;right:20px;left:20px;display:flex;justify-content:space-between;font-size:12px;color:#94A3B8}}.ft b{{color:#22D3EE}}
.t{{display:flex;flex-direction:column;justify-content:flex-end;background-size:cover;background-position:center}}
.t:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,17,34,.35),rgba(10,17,34,.97) 60%)}}
.t>*{{position:relative;z-index:1}}.t small{{color:#22D3EE;font-weight:bold;font-size:15px}}.t h1{{font-size:29px;margin:8px 0 14px;line-height:1.5}}.t p{{color:#94A3B8;margin:0 0 30px}}
.bar{{position:absolute;bottom:0;left:0;right:0;height:6px;background:#22D3EE;z-index:1}}
.t .in{{position:relative;z-index:1}}
@media (min-width:900px){{
.sl{{padding:0 0 80px;display:flex;flex-direction:column}}.sl:before{{width:420px;height:420px;top:-140px;left:-120px}}
.ph{{margin:0;height:34vh;flex:none}}
.in{{width:100%;max-width:1040px;margin:0 auto;padding:48px 40px 0}}
.t{{justify-content:flex-end}}.t .in{{padding-bottom:60px}}
h2{{font-size:36px;margin-bottom:30px}}.ln{{width:64px;height:5px}}
.c,.st{{font-size:21px;padding:18px 22px;margin-bottom:14px}}.n{{width:40px;height:40px;font-size:18px}}.st .n{{width:46px;height:46px;font-size:21px}}
.g{{gap:16px}}.g div{{padding:22px}}.g b{{font-size:23px}}.g span{{font-size:17px}}
.hd{{font-size:20px}}.ck{{font-size:19px;padding:14px 18px}}
.chk{{display:grid;grid-template-columns:1fr 1fr;gap:0 24px;align-items:start}}
.pw{{font-size:18px}}.pw th{{font-size:16px}}.pw td{{padding:14px 12px}}
.q{{font-size:28px;padding:26px}}.nt{{font-size:16px}}.cr{{font-size:13px}}
.t small{{font-size:19px}}.t h1{{font-size:46px}}.t p{{font-size:20px}}
.ft{{max-width:1040px;margin:0 auto;padding:0 40px;font-size:14px}}
}}"""
h=[f"<!doctype html><html lang=fa><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>ارائه امنیت</title><style>{css}</style></head><body><div class=wrap>"]
h.append(f"<section class='sl t' style=\"background-image:url({img('t.jpg')})\"><div class=in><div class=ln></div><small>ارائه‌دهنده</small><h1>{UNIT}</h1><p>تاریخ: ۶ دی ۱۴۰۵</p></div><div class=bar></div></section>")
for i,(t,im,k,b,nt) in enumerate(S,2):
    h.append("<section class=sl>"+(f"<div class=ph style=\"background-image:url({img(im)})\"></div>" if im else "")+f"<div class=in><div class=ln></div><h2>{t}</h2>")
    if k in("list","end"):
        h+= [f"<div class=c><span class=n>{str(j).translate(fa)}</span>{x}</div>" for j,x in enumerate(b,1)]
    elif k=="grid":
        h.append("<div class=g>"+"".join(f"<div><i></i><b>{a}</b><span>{c}</span></div>" for a,c in b)+"</div>")
    elif k=="pw":
        hd=b[0]; h.append("<table class=pw><tr>"+"".join(f"<th>{x}</th>" for x in hd)+"</tr>"+"".join("<tr>"+"".join(f"<td>{x}</td>" for x in r)+"</tr>" for r in b[1:])+"</table><div class=cr>بدترین حالت، جست‌وجوی کامل با یک کارت RTX 5090</div>")
    elif k=="steps":
        h+= [f"<div class=st><span class=n>{str(j).translate(fa)}</span>{x}</div>" for j,x in enumerate(b,1)]
    elif k=="check":
        h.append("<div class=chk>")
        for (hd,rows),col in zip(b,("#22D3EE","#818CF8")):
            h.append(f"<div><div class=hd style='background:{col}'>{hd}</div>"+"".join(f"<div class=ck><i style='background:{col}'>✓</i>{r}</div>" for r in rows)+"</div>")
        h.append("</div>")
    if k=="end": h.append("<div class=q>اگر سوالی دارید مطرح کنید</div><div class=cr>منابع تصاویر: Unsplash.com</div>")
    h.append(f"<details class=nt><summary>نکته گوینده</summary>{nt}</details></div><div class=ft><span>{UNIT}</span><b>{str(i).translate(fa)} / {str(N).translate(fa)}</b></div></section>")
h.append("</div><script>var w=document.querySelector('.wrap');document.addEventListener('keydown',function(e){var k=e.key,d=0;if(k=='ArrowDown'||k=='PageDown'||k==' ')d=1;if(k=='ArrowUp'||k=='PageUp')d=-1;if(!d)return;e.preventDefault();var s=[].slice.call(document.querySelectorAll('.sl')),i=Math.round(w.scrollTop/innerHeight);i=Math.max(0,Math.min(s.length-1,i+d));s[i].scrollIntoView({behavior:'smooth'})})</script></body></html>")
open("ارائه-امنیت-حراست.html","w").write("".join(h)); print("ok")
