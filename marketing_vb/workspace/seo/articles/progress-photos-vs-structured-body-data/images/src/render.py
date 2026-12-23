"""Renders the cover, the og image and Image 1. Run from this folder: python3 render.py
Satoshi is read from ~/.local/share/fonts/satoshi/ or Vadim's path; without it DM Sans is the stand-in."""
import os,re,subprocess
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));IC=os.path.join(H,"../../../_visual-src-2026-12-08/icons");B=os.path.join(H,"_build");os.makedirs(B,exist_ok=True)
def ic(n): return re.sub(r"<!--.*?-->","",open(f"{IC}/{n}.svg").read(),flags=re.S)
FD=next((d for d in(os.path.expanduser("~/.local/share/fonts/satoshi"),"/home/vadim_prod/.local/share/fonts/satoshi") if os.path.exists(d+"/Satoshi-Bold.otf")),None)
FF="".join(f"@font-face{{font-family:Satoshi;src:url(file://{FD}/Satoshi-{n}.otf);font-weight:{w}}}" for n,w in(("Regular",400),("Medium",500),("Bold",700))) if FD else ""
CSS=FF+"*{box-sizing:border-box;margin:0;padding:0}body{font-family:Satoshi,'DM Sans',sans-serif;color:#050F40;overflow:hidden}svg{display:block}"
# Cover background: soft teal, Asselya's choice on 2026-12-23 from three options shown beside the hub feed.
BG="radial-gradient(55% 65% at 74% 42%,rgba(214,240,238,.85),rgba(214,240,238,0) 72%),linear-gradient(155deg,#B9E0DD 0%,#93CCC9 55%,#6FB4B3 100%)"
SUB="#1B2350";SH="15,60,65"
def cover(W,Hh,s,x):
    fields=[("ruler","Waist and hips","Measured"),("chart-pie","Body fat","Estimate"),("calculator","BMI","Calculated"),("clock","Date and time","Logged"),("hash","Scan ID","Logged")]
    rows="".join(f"<div class=r><i>{ic(a)}</i><b>{b}</b><em>{c}</em></div>" for a,b,c in fields)
    return f"""<style>{CSS}.s{{position:relative;width:{W}px;height:{Hh}px;background:{BG}}}
.z{{position:absolute;left:0;top:0;width:1774px;height:1158px;transform:scale({s}) translate({x[0]}px,{x[1]}px);transform-origin:0 0}}
.logo{{position:absolute;left:96px;top:196px;height:42px}}.t{{position:absolute;left:96px;top:330px;width:760px}}h1{{font-size:92px;line-height:1.03;letter-spacing:-.03em;font-weight:700}}p{{font-size:36px;line-height:1.35;font-weight:500;color:{SUB};margin-top:34px;width:640px}}
.ph{{position:absolute;background:#fff;padding:16px 16px 58px;border-radius:14px;box-shadow:0 26px 60px rgba({SH},.20)}}.ph div{{width:100%;height:100%;border-radius:6px;background-size:cover}}
.c{{position:absolute;left:1190px;top:478px;width:488px;background:#fff;border-radius:28px;padding:30px 34px 20px;box-shadow:0 34px 80px rgba({SH},.26)}}.c h2{{font-size:34px;letter-spacing:-.01em;margin-bottom:14px}}
.r{{display:flex;align-items:center;height:76px;border-top:2px solid #E6ECEA;font-size:29px}}.r i{{width:46px}}.r svg{{width:30px;height:30px;color:#143DFF}}.r b{{font-weight:700}}.r em{{margin-left:auto;font-style:normal;font-weight:500;font-size:27px;color:#46516A}}</style>
<div class=s><div class=z><img class=logo src="../3dlook-logo-black.svg"><div class=t><h1>From Photos to<br>Comparable<br>Body Data</h1><p>Progress records in virtual<br>weight-loss programs</p></div>
<div class=ph style="left:880px;top:204px;width:360px;height:520px;transform:rotate(-6deg)"><div style="background-image:url(../front-clean.jpg);background-size:128%;background-position:50% 4%"></div></div>
<div class=ph style="left:1286px;top:192px;width:300px;height:430px;transform:rotate(5deg)"><div style="background-image:url(../side-clean.jpg);background-size:112%;background-position:50% 6%"></div></div>
<div class=c><h2>Check-in record</h2>{rows}</div></div></div>"""
def paths():
    def col(t,st): return f"<div class=col><h2>{t}</h2>"+"<u></u>".join(f"<div class=st><i>{ic(a)}</i><span>{b}</span></div>" for a,b in st)+"</div>"
    return f"""<style>{CSS}.s{{position:relative;width:1200px;height:1200px;background:linear-gradient(165deg,#fff,#F7F8FA 55%,#EEF0F4);padding:64px 60px}}h1{{font-size:62px;line-height:1.08;letter-spacing:-.025em;width:1000px}}
.g{{display:flex;gap:32px;margin-top:44px}}.col{{width:524px;background:#fff;border:2px solid #DFE3EC;border-radius:32px;padding:34px 34px 36px;box-shadow:0 20px 50px rgba(11,15,46,.07)}}h2{{font-size:46px;line-height:1.1;letter-spacing:-.015em;height:102px;margin-bottom:22px}}
.st{{display:flex;align-items:center;gap:24px;height:172px;background:#F5F6F9;border-radius:22px;padding:0 24px;font-size:42px;line-height:1.14;font-weight:500}}.st svg{{width:58px;height:58px;stroke-width:1.7;color:#143DFF}}u{{display:block;width:4px;height:28px;background:#B9C0D0;margin:0 auto}}
.f{{margin-top:32px;height:112px;border-radius:26px;background:#050F40;color:#fff;font-size:44px;font-weight:700;display:flex;align-items:center;justify-content:center;gap:20px}}.f svg{{width:50px;height:50px}}</style>
<div class=s><h1>Two ways a check-in image enters the record</h1><div class=g>{col("Conventional photo upload",[("user","Photo chosen by the patient"),("image","Image file"),("clipboard-list","Visual review")])}{col("FitXpress guided capture",[("smartphone","Live front and side photos"),("file-text","Dated record with scan ID"),("clipboard-list","Program review")])}</div>
<div class=f>{ic("user-round-check")}Identity check: set by the program</div></div>"""
for n,h,W,Hh in(("progress-photos-vs-structured-body-data-cover",cover(1774,1158,1,(0,0)),1774,1158),("progress-photos-vs-structured-body-data-cover-og",cover(1200,630,.676,(0,-118)),1200,630),("progress-photo-upload-vs-guided-capture-paths",paths(),1200,1200)):
    open(f"{B}/{n}.html","w").write("<!doctype html><meta charset=utf-8>"+h)
    subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",f"--window-size={W},{Hh+200}","--virtual-time-budget=3000",f"--screenshot={B}/{n}.png",f"file://{B}/{n}.html"],capture_output=True)
    im=Image.open(f"{B}/{n}.png").convert("RGB").crop((0,0,W,Hh));im.save(f"{H}/../{n}.webp",quality=88,method=6);print(n,im.size,os.path.getsize(f"{H}/../{n}.webp")//1024,"KB", "Satoshi" if FD else "DM Sans stand-in")
