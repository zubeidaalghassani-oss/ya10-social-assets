import asyncio, pathlib
from playwright.async_api import async_playwright
H="""<html><head><meta charset='utf-8'><style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:radial-gradient(circle at 80% 0%,#5a0f1a 0%,#0b0b0b 55%);color:#f6efe2;font-family:'DejaVu Sans Condensed','DejaVu Sans',Arial,sans-serif;position:relative;overflow:hidden}
.bar{position:absolute;left:0;top:0;width:18px;height:100%;background:#c8102e}
.brand{position:absolute;left:80px;top:70px;font-size:30px;letter-spacing:7px;font-weight:700;color:#c8102e}
.ar0{position:absolute;right:80px;top:62px;font-size:44px;font-weight:700;direction:rtl}
.wrap{position:absolute;left:80px;right:80px;top:190px}
.tag{display:inline-block;background:#c8102e;font-size:34px;font-weight:700;letter-spacing:4px;padding:14px 30px;transform:skewX(-8deg)}
h1{font-size:118px;line-height:.95;font-weight:800;margin-top:40px}
h1 span{color:#c8102e}
.date{margin-top:36px;border:3px solid #c8102e;padding:34px 40px;border-radius:12px}
.date b{font-size:84px;display:block;line-height:1}
.date i{font-style:normal;font-size:48px;color:#e8e2d6;display:block;margin-top:14px}
.free{font-size:56px;font-weight:800;margin-top:32px}
.free span{color:#c8102e}
.ar{direction:rtl;text-align:right;font-size:44px;line-height:1.5;margin-top:22px;border-top:3px solid #c8102e66;padding-top:26px}
.foot{position:absolute;left:80px;right:80px;bottom:50px;display:flex;justify-content:space-between;align-items:center}
.dm{white-space:nowrap;background:#c8102e;font-size:40px;font-weight:800;padding:18px 36px;border-radius:60px}
.sm{font-size:26px;color:#aaa;text-align:right}
</style></head><body><div class='bar'></div>
<div class='brand'>YA10 ACADEMY</div><div class='ar0'>يوم التقييم</div>
<div class='wrap'><div class='tag'>SAVE THE DATE</div>
<h1>ASSESSMENT<br><span>DAY</span></h1>
<div class='date'><b>SUN 20 DEC</b><i>12:30 – 4:30 PM &nbsp;·&nbsp; Ages 5–16</i></div>
<div class='free'>100% <span>FREE</span> for every player</div>
<div class='ar'>الأحد ٢٠ ديسمبر · ١٢:٣٠ – ٤:٣٠ مساءً<br>مجاناً لكل اللاعبين من ٥ إلى ١٦ سنة</div></div>
<div class='foot'><div class='dm'>DM us ASSESS</div><div class='sm'>Venue details coming soon · @ya10.academy</div></div>
</body></html>"""
pathlib.Path('t.html').write_text(H,encoding='utf-8')
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        await pg.goto("file://"+str(pathlib.Path('t.html').resolve()))
        await pg.screenshot(path="post.png"); await b.close()
asyncio.run(m())
