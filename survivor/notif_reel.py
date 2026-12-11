"""Reel with a phone-notification card (generic, no brand) + hook text, all visible from frame 1 (user, Dec 10:
viewers decide in 1-2 s, so nothing is held back). Same photo motion as photo_reel.py, 7 s, loops.
Usage: python3 notif_reel.py <photo> "<sender>" "<message>" "<line1>\\n<line2>\\nRead the caption." out.mp4
"""
import sys, os, subprocess, tempfile, html
from playwright.sync_api import sync_playwright
src, sender, msg, text, out = sys.argv[1:6]
secs = float(os.environ.get("SECS", "7"))
lines = "".join(f"<p><span>{html.escape(l.strip())}</span></p>" for l in text.split("\\n") if l.strip())
doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:Inter,Helvetica,Arial,sans-serif}}
.glow{{position:absolute;left:-10%;right:-10%;top:52%;height:70%;transform:translateY(-50%);
 background:radial-gradient(ellipse at center,rgba(0,0,0,.55) 0%,rgba(0,0,0,.3) 50%,rgba(0,0,0,0) 74%)}}
.wrap{{position:absolute;left:90px;right:90px;top:50%;transform:translateY(-50%)}}
.n{{background:rgba(245,245,247,.93);border-radius:44px;padding:30px 34px;display:flex;gap:26px;align-items:flex-start;
 box-shadow:0 18px 50px rgba(0,0,0,.45);margin-bottom:64px}}
.ic{{width:92px;height:92px;border-radius:22px;background:#3b82f6;flex:none;display:flex;align-items:center;justify-content:center}}
.ic div{{width:50px;height:40px;background:#fff;border-radius:20px;position:relative}}
.ic div:after{{content:"";position:absolute;left:8px;bottom:-9px;border:9px solid transparent;border-top-color:#fff;border-left-color:#fff}}
.b{{flex:1}} .top{{display:flex;justify-content:space-between;font-size:34px;color:#111;font-weight:700}}
.top span{{font-weight:500;color:#777;font-size:30px}} .m{{font-size:38px;color:#111;margin-top:8px;line-height:1.25}}
.t{{text-align:center;font-family:Lora,serif}} p{{margin:0 0 26px;line-height:1.22}}
.t span{{font-weight:700;font-size:58px;color:#fff;-webkit-text-stroke:3px #000;paint-order:stroke fill;
 text-shadow:0 2px 4px rgba(0,0,0,.9),0 4px 18px rgba(0,0,0,.75)}}
</style></head><body><div class="glow"></div><div class="wrap">
<div class="n"><div class="ic"><div></div></div><div class="b"><div class="top">{html.escape(sender)}<span>now</span></div>
<div class="m">{html.escape(msg)}</div></div></div><div class="t">{lines}</div></div></body></html>"""
tmp = tempfile.mkdtemp(); ov = os.path.join(tmp, "ov.png")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.set_content(doc)
    pg.evaluate("async () => { await document.fonts.ready; }"); pg.screenshot(path=ov, omit_background=True); b.close()
n = int(secs * 30)
vf = (f"[0:v]scale=4320:7680:force_original_aspect_ratio=increase,crop=4320:7680,"
      f"zoompan=z='1+0.12*on/{n}':x='(iw-iw/zoom)*(0.4+0.2*on/{n})':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,"
      f"noise=alls=7:allf=t,vignette=PI/5[b];[b][1:v]overlay=0:0,format=yuv420p[v]")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", src, "-i", ov, "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                "-filter_complex", vf, "-map", "[v]", "-map", "2:a", "-t", str(secs), "-c:v", "libx264", "-preset", "medium", "-crf", "23",
                "-maxrate", "7M", "-bufsize", "14M", "-profile:v", "high", "-level", "4.1", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print(out, secs, "s")
