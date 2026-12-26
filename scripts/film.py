#!/usr/bin/env python3
"""Join story clips into one film, or turn a video into pictures so Claude can look at it.

  python3 film.py join scene1.mp4 scene2.mp4 -o film.mp4
  python3 film.py join scene1.mp4@0.4-14.2 scene2.mp4@1- -o film.mp4 --music song.mp3
  python3 film.py sheet film.mp4

clip.mp4@START-END keeps only those seconds. Either side may be left out. The same clip can be used twice.
Needs Python 3.8+ and ffmpeg. Nothing else to install, and nothing leaves this computer."""
import argparse, json, os, re, shutil, subprocess, sys

def stop(msg): sys.exit("STOP: " + msg)
def run(cmd):
    r = subprocess.run([str(c) for c in cmd], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode: stop("ffmpeg could not do this:\n" + r.stderr.decode(errors="replace")[-1200:])
    return r
def probe(path):
    if not os.path.isfile(path): stop("file not found: " + path)
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode: stop("this is not a video or sound file: " + path)
    j = json.loads(r.stdout); s = j["streams"]
    v = next((x for x in s if x["codec_type"] == "video" and not x.get("disposition", {}).get("attached_pic")), None)
    w, h, fps = 0, 0, 0.0
    if v:
        w, h = v["width"], v["height"]
        rot = next((abs(int(float(x["rotation"]))) for x in v.get("side_data_list", []) if "rotation" in x), 0)
        if rot in (90, 270): w, h = h, w
        n, d = (v.get("avg_frame_rate") or "0/1").split("/"); fps = float(n) / float(d) if float(d) else 0.0
    dur = float((v or {}).get("duration") or j.get("format", {}).get("duration") or 0)
    return dict(w=w, h=h, fps=fps, dur=dur, video=bool(v), audio=any(x["codec_type"] == "audio" for x in s))

def clip(arg):
    m = None if os.path.isfile(arg) else re.match(r"^(.*)@(\d+(?:\.\d+)?)?-(\d+(?:\.\d+)?)?$", arg)
    path, a, b = (m.group(1), m.group(2), m.group(3)) if m else (arg, None, None)
    i = probe(path)
    if not i["video"]: stop("there is no picture in " + path)
    a = float(a or 0); b = min(float(b) if b else i["dur"], i["dur"])
    if b - a < 0.1: stop(f"nothing is left of {path}: it is {i['dur']:.2f} s long and you asked for {a}-{b}")
    return dict(i, path=path, a=a, b=b)

def join(o):
    C = [clip(c) for c in o.clips]; out = os.path.abspath(o.output)
    if any(os.path.abspath(c["path"]) == out for c in C): stop("the new film needs a different name from its clips")
    if os.path.exists(out) and not o.force: stop(f"{o.output} exists already. Choose a new name, or add --force to replace it")
    if o.size:
        m = re.match(r"^(\d+)x(\d+)$", o.size) or stop("--size looks like 1920x1080"); W, H = int(m.group(1)), int(m.group(2))
    else: W, H = C[0]["w"], C[0]["h"]
    W -= W % 2; H -= H % 2; F = o.fps or round(C[0]["fps"], 3) or 24
    cmd, g, t, joins = ["ffmpeg", "-v", "error", "-y"], "", 0.0, []
    for k, c in enumerate(C):
        n = max(1, round((c["b"] - c["a"]) * F)); d = n / F; joins.append(t); t += d
        cmd += ["-ss", f"{c['a']:.4f}", "-t", f"{d + .5:.4f}", "-i", c["path"]]
        # picture: same size, bars instead of stretching, an exact number of frames. sound: exactly as long, no click at the cut
        g += (f"[{k}:v:0]fps={F},scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,"
              f"tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n},setpts=N/({F}*TB),format=yuv420p[v{k}];")
        src = f"[{k}:a:0]aresample=48000,aformat=channel_layouts=stereo," if c["audio"] else "anullsrc=r=48000:cl=stereo,"
        g += f"{src}apad,atrim=0:{d:.6f},asetpts=N/SR/TB,afade=t=in:d=0.01,afade=t=out:st={max(0, d - .01):.6f}:d=0.01[a{k}];"
    N = len(C); g += "".join(f"[v{k}][a{k}]" for k in range(N)) + f"concat=n={N}:v=1:a=1[v][nat];"
    if o.music:
        if not probe(o.music)["audio"]: stop("there is no sound in " + o.music)
        cmd += ["-stream_loop", "-1", "-i", o.music]
        g += (f"[nat]asplit[n1][key];[{N}:a:0]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{t:.6f},asetpts=N/SR/TB,volume={o.music_db}dB,"
              f"afade=t=out:st={max(0, t - 1):.4f}:d=1[mu];[mu][key]sidechaincompress=threshold=0.06:ratio=3:attack=20:release=350[md];"
              "[n1][md]amix=inputs=2:duration=first:normalize=0[mix]")
    else: g += "[nat]anull[mix]"
    tmp = out + ".part.mkv"
    try:
        run(cmd + ["-filter_complex", g, "-map", "[v]", "-map", "[mix]", "-c:v", "libx264", "-crf", str(o.crf), "-preset", "medium", "-c:a", "pcm_s24le", tmp])
        e = run(["ffmpeg", "-hide_banner", "-i", tmp, "-vn", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"]).stderr.decode(errors="replace")
        L = json.loads(e[e.rindex("{"):e.rindex("}") + 1]); quiet = L["input_i"] in ("-inf", "inf") or float(L["input_i"]) < -60
        af = [] if quiet else ["-af", f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={L['input_i']}:measured_TP={L['input_tp']}:measured_LRA={L['input_lra']}:measured_thresh={L['input_thresh']}:offset={L['target_offset']},aresample=48000"]
        run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-c:v", "copy", *af, "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-f", "mp4", out + ".part.mp4"]); os.replace(out + ".part.mp4", out)
    finally:
        for p in (tmp, out + ".part.mp4"):
            if os.path.exists(p): os.remove(p)
    r = probe(out); print(f"{o.output}: {r['dur']:.2f} s, {r['w']}x{r['h']}, {F:g} fps, sound " + ("silent in all clips" if quiet else "evened out to about -14 LUFS"))
    if N > 1: print("look at the joins at: " + ", ".join(f"{x:.2f} s" for x in joins[1:]))
    odd = [c["path"] for c in C if abs(c["w"] / c["h"] - W / H) > .02]
    if odd: print("black bars were added to keep the shape of: " + ", ".join(odd))
    mute = [c["path"] for c in C if not c["audio"]]
    if mute: print("no sound in: " + ", ".join(mute))

def sheet(o):
    i = probe(o.video)
    if not i["video"]: stop("there is no picture in " + o.video)
    base = os.path.splitext(o.video)[0] + "-sheet"; tall = i["h"] > i["w"]; cols, rows, w = (8, 3, 220) if tall else (6, 6, 320)
    for f in os.listdir(os.path.dirname(os.path.abspath(o.video))):
        if re.match(re.escape(os.path.basename(base)) + r"-\d\d\.jpg$", f): os.remove(os.path.join(os.path.dirname(os.path.abspath(o.video)), f))
    run(["ffmpeg", "-v", "error", "-y", "-i", o.video, "-vf", f"fps={o.per_second},scale={w}:-2,tile={cols}x{rows}:padding=4", "-q:v", "3", base.replace("%", "%%") + "-%02d.jpg"])
    k = 1
    while os.path.exists(f"{base}-{k:02d}.jpg"): print(f"{base}-{k:02d}.jpg"); k += 1
    print(f"left to right, {o.per_second} pictures a second, {cols * rows} on a page. {i['dur']:.2f} s, sound: {'yes' if i['audio'] else 'none'}")

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
j = s.add_parser("join"); j.add_argument("clips", nargs="+"); j.add_argument("-o", "--output", required=True); j.add_argument("--music"); j.add_argument("--music-db", type=float, default=-12)
j.add_argument("--size", help="for example 1920x1080. Default: the first clip"); j.add_argument("--fps", type=float); j.add_argument("--crf", type=int, default=16); j.add_argument("--force", action="store_true")
h = s.add_parser("sheet"); h.add_argument("video"); h.add_argument("--per-second", type=float, default=2)
if __name__ == "__main__":
    a = p.parse_args()
    for x in ("ffmpeg", "ffprobe"):
        if not shutil.which(x): stop("ffmpeg is not installed. Mac: brew install ffmpeg. Windows: winget install ffmpeg. Linux: sudo apt install ffmpeg")
    (join if a.do == "join" else sheet)(a)
