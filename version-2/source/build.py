"""ساخت فایل نهایی: python3 -I build.py <آدرس آنلاین> <پوشهٔ فونت‌ها> <خروجی> [نشانی حافظهٔ آنلاین]"""
import re,base64,sys,os,glob
here=os.path.dirname(os.path.abspath(__file__));url,fd,out=sys.argv[1:4];NETU=(sys.argv+[''])[4]
AR='U+0600-06FF,U+200C-200E,U+2010-2011,U+FB50-FDFF,U+FE70-FEFC';LA='U+0000-00FF,U+2000-200B,U+2018-2026'
FONTS=[('Katibeh','katibeh',400),('Lalezar','lalezar',400),('Changa','changa',800),('ReemKufi','reem-kufi',700),('Markazi','markazi-text',700),('Mirza','mirza',700),('ElMessiri','el-messiri',700),('Handjet','handjet',600),('Marhey','marhey',700),('Gulzar','gulzar',400),('ArefRuqaa','aref-ruqaa',700),('Lemonada','lemonada',700)]
faces=''
def add(n,path,w,u):
  global faces
  b=base64.b64encode(open(path,'rb').read()).decode();faces+="@font-face{font-family:%s;font-weight:%s;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}\n"%(n,w,b,u)
for s,u in(('arabic',AR),('latin',LA)):
  add('Vazir',glob.glob(fd+'/vazir-var/vazirmatn-%s-wght-normal.woff2'%s)[0],'100 900',u)
for n,p,w in FONTS:add(n,glob.glob(fd+'/fontsource-%s-6.0.0.tgz/package/files/%s-arabic-%d-normal.woff2'%(p,p,w))[0],'400 900',AR)
r=lambda f:open(os.path.join(here,f),encoding='utf8').read()
JS=['engine.js','art.js','geo.js','bank1.js','bank2.js','places.js','engine2.js','special.js','crime.js','icons.js','spots.js','props.js','themes.js','desk.js','tg.js','net.js','guide.js','app.js']
html='''<!DOCTYPE html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>پروندهٔ سری | کارآگاه نقشهٔ گمشده</title>
<meta property="og:title" content="پروندهٔ سری، ۱۱ سال به بالا"><meta property="og:description" content="بازی کارآگاهی و معمایی برای نوجوان‌ها و بزرگ‌ترها، ۱۱ سال به بالا. رایگان و بدون ثبت‌نام.">
<meta name="claude:search" content="A Persian, right-to-left treasure hunt game for families. One player builds a mission: a place (home, garden, school, office, amusement park or a custom place), hiding spots, one of ten illustrated themes or three classic worlds, puzzles, a printable cut-up map and a secret message. The other opens the mission link, answers theme questions, solves puzzles, enters codes found on paper pieces and completes the map. Also solo practice, a puzzle of the day, badges and a notebook. Detective game, scavenger hunt, escape room.">
<meta name="author" content="azm.molaie@gmail.com">
<!-- برنامه‌نویسی و پشتیبانی کد: azm.molaie@gmail.com -->
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#4a2f1e">
<!-- Fonts (SIL Open Font License 1.1): Vazirmatn, Katibeh, Lalezar, Changa, Reem Kufi, Markazi Text, Mirza, El Messiri, Handjet, Marhey, Gulzar, Aref Ruqaa, Lemonada. Map outlines: Natural Earth (public domain). -->
<style id="css">'''+faces+re.sub(r'/\*.*?\*/','',r('style.css')+r('themes.css')+r('guide.css')+r('tg.css')+r('net.css'),flags=re.S)+'''</style></head><body data-t="core" data-on="desk">
<div id="bg"></div><div id="top"></div><main id="app"></main><div id="nosave" hidden>در این مرورگر پیشرفت ذخیره نمی‌شود. بازی کار می‌کند، ولی صفحه را نبند.</div>
<div id="print"></div><canvas id="fx" hidden></canvas><dialog id="dlg"></dialog><div id="toast" role="status"></div>
<script>{
'''+''.join(r(f) for f in JS).replace('__ONLINE__',url).replace('__NET__',NETU)+'''
}</script></body></html>'''
open(out,'w',encoding='utf8').write(html);print(len(html))
