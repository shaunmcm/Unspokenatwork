"""Turn a still photo into a short, loopable 9:16 Reel (1080x1920, 30 fps):
full hook text on screen from frame 1 (plain bold white, no boxes), push-in + drift + light grain on the photo (Nov 11), serif text,
NO music (user, Nov 7): a silent audio track so the user adds a sound in Instagram. Length = time to read the text twice (min 7 s), so it loops.

Usage: TEXT_Y=0.3 python3 photo_reel.py <photo> "<text with \\n>" out.mp4
"""
import sys, os, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from overlay_text import overlay_png
from render_reel import music

src, text, out = sys.argv[1], sys.argv[2], sys.argv[3]
words = len(text.replace("\\n", " ").split())
secs = max(7.0, round(0.32 * words + 2.0, 1))
tmp = tempfile.mkdtemp()
ov = os.path.join(tmp, "ov.png"); overlay_png(text, 1080, 1920, ov)
# Staged reveal (Dec 10 views fix): STAGED=1 shows line 1, then line 2, then line 3, so people keep watching.
staged = os.environ.get("STAGED") == "1"
if staged:
    nl = len([x for x in text.split("\\n") if x.strip()])
    ovs = []
    for k in range(1, nl + 1):
        os.environ["VISIBLE"] = str(k); f = os.path.join(tmp, f"ov{k}.png"); overlay_png(text, 1080, 1920, f); ovs.append(f)
    os.environ.pop("VISIBLE", None)
    t2 = float(os.environ.get("T2", "2.4")); t3 = float(os.environ.get("T3", "5.2"))
    secs = float(os.environ.get("SECS", t3 + 3.0))
n = int(secs * 30)
# Motion (user, Nov 11: "some sort of motion in the photo"): visible push-in (1.0 -> 1.16) with a slow sideways drift,
# a gentle light "breathing" and fine film grain. Only the photo moves; the text stays still and readable.
pan = os.environ.get("PAN", "right")  # right | left
dx = "(iw-iw/zoom)*(0.35+0.3*on/%d)" % n if pan == "right" else "(iw-iw/zoom)*(0.65-0.3*on/%d)" % n
vf = (f"[0:v]scale=4320:7680:force_original_aspect_ratio=increase,crop=4320:7680,"
      f"zoompan=z='1+0.16*on/{n}':x='{dx}':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30,"
      f"eq=brightness='0.02*sin(2*PI*t/{secs})':eval=frame,noise=alls=7:allf=t,vignette=PI/5[b];"
      f"[b][1:v]overlay=0:0,format=yuv420p[v]")
inputs = ["-i", ov]; amap = "2:a"
if staged:
    times = [0.0, t2, t3] + [t3] * 10
    chain = vf.split("[b][1:v]overlay")[0].rstrip(";")
    prev = "b"
    for i, f in enumerate(ovs):
        start = times[i]; end = times[i + 1] if i + 1 < len(ovs) else 9999
        nxt = f"o{i}"
        chain += f";[{prev}][{i+1}:v]overlay=0:0:enable='between(t,{start},{end - 0.001})'[{nxt}]"
        prev = nxt
    vf = chain + f";[{prev}]format=yuv420p[v]"
    inputs = sum([["-i", f] for f in ovs], []); amap = f"{len(ovs)+1}:a"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", src] + inputs + ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                "-filter_complex", vf, "-map", "[v]", "-map", amap, "-t", str(secs), "-c:v", "libx264",
                "-preset", "medium", "-crf", "23", "-maxrate", "7M", "-bufsize", "14M", "-profile:v", "high", "-level", "4.1", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out],
               check=True)
print(out, secs, "s")
