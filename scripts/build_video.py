#!/usr/bin/env python3
"""Build STAKEBOND demo-video.mp4 from real Studionet demo data.

Static designed frames (no camera motion, no shake), narration via Muse
TTS, burned subtitles in a bottom bar that never covers frame content.
Run with portal-venv python. Data: web/data.json (real tx hashes).
"""
import asyncio, json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
WORK = "/tmp/stakebondvid"
os.makedirs(WORK, exist_ok=True)
W, H = 1280, 720
BG = (11, 18, 32); FG = (241, 245, 249); ACC = (56, 189, 248)
ORG = (249, 115, 22); GRN = (34, 197, 94); YEL = (250, 204, 21); RED = (248, 113, 113)
D = json.load(open(os.path.join(ROOT, "web", "data.json")))
V1, V2 = D["verdicts"]

def font(sz, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def subtitle_bar(d, subtitle):
    d.rectangle([0, H - 124, W, H], fill=(0, 0, 0))
    sf = font(28)
    lines = wrap(d, subtitle, sf, W - 120)
    if len(lines) > 3:
        sf = font(22); lines = wrap(d, subtitle, sf, W - 120)[:4]; sy = H - 118
        for l in lines: d.text((60, sy), l, font=sf, fill=(255, 255, 255)); sy += 28
        return
    sy = H - 112
    for l in lines: d.text((60, sy), l, font=sf, fill=(255, 255, 255)); sy += 37

def frame(idx, title, body, subtitle, logo=False, bars=None):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    if logo:
        lg = Image.open(os.path.join(ROOT, "logo.png")).convert("RGB"); lg.thumbnail((300, 300))
        img.paste(lg, (80, 110)); y = 140
        d.text((430, y), "STAKEBOND", font=font(60), fill=FG); y += 84
        d.text((430, y), "Validator conduct bonds,", font=font(36), fill=ACC); y += 50
        d.text((430, y), "adjudicated by consensus", font=font(36), fill=ACC); y += 64
        d.text((430, y), "Live on GenLayer Studionet", font=font(30), fill=YEL)
    else:
        d.text((60, 48), title, font=font(42), fill=YEL); y = 122
        for line in body:
            color = GRN if line.startswith("+") else RED if line.startswith("x") else ORG if line.startswith(">") else FG
            for wl in wrap(d, line, font(30, bold=False), W - 120):
                d.text((60, y), wl, font=font(30, bold=False), fill=color); y += 42
            y += 8
        if bars:
            for label, segs, total in bars:
                d.text((60, y), label, font=font(26), fill=FG); y += 38
                cx = 60; full = 1000
                for val, color in segs:
                    sw = full * val / total
                    if sw > 0: d.rectangle([cx, y, cx + sw, y + 36], fill=color); cx += sw
                y += 56
    subtitle_bar(d, subtitle)
    path = os.path.join(WORK, f"frame{idx}.png"); img.save(path); return path

SCENES = [
    ("", [], "A validator primes itself while its node is offline. Who judges the breach, and who holds the bond?", True, None),
    ("The problem is judgment", ["Conduct rules are clear. Evidence is not:",
     "logs, priming records, signature audits, a defense.",
     "A deterministic contract cannot weigh that record.",
     "A single off-chain judge must be trusted with bonds."],
     "Conduct rules are clear, but evidence is logs, records and a defense. A deterministic contract cannot weigh that, and a single judge should not hold other people's bonds.", False, None),
    ("Sealed rules, escrowed bond", ["1 Register: rules + bond + defense window sealed by snapshot hash",
     "2 Post bond: exact amount held in escrow",
     "3 File claim: verbatim clause + requested slash in bps",
     "4 Defend inside the window, then consensus adjudicates"],
     "STAKEBOND seals the rules, bond and defense window under a snapshot hash. The validator posts the exact bond. A challenger cites a verbatim clause, and the validator defends.", False, None),
    ("Consensus verdict 1 — UPHELD", ["> Priming while offline · requested 2500 bps · defense heard",
     "+ UPHELD · slash 2500 bps · 0.0125 GEN paid to challenger",
     "Quote: \"Priming record: validator primed itself at epoch 3",
     "block 944405 while the node was offline.\"",
     "tx " + V1["tx"][:34] + "…"],
     "Claim one: priming while offline, defense heard. Consensus upholds it at twenty-five hundred basis points. The challenger receives exactly zero point zero one two five GEN.", False, None),
    ("Consensus verdict 2 — REJECTED", ["> Alleged double-sign · requested 5000 bps · no defense",
     "+ REJECTED · 0 bps · bond held unchanged",
     "Audit: exactly one signature observed.",
     "No second conflicting signature exists.",
     "tx " + V2["tx"][:34] + "…"],
     "Claim two alleges double-signing, but its own audit shows exactly one signature. Consensus rejects it at zero basis points, and that claim fingerprint is locked against re-filing.", False, None),
    ("Guards proven on-chain", ["x Close or withdraw with an open claim — rejected",
     "x Adjudicate replay — rejected, verdict sealed",
     "x Refile a rejected fingerprint — rejected",
     "x Withdraw replay — rejected, exactly once",
     "+ 6 negative proofs, state preserved by readbacks"],
     "Six negative proofs finalized on-chain: closing with an open claim, replaying adjudication, re-filing a rejected claim, and double withdrawal are all rejected with state preserved.", False, None),
    ("Conservation, read back on-chain", ["Validator A: 0.05 = 0.0125 slashed + 0.0375 returned",
     "Validator B: 0.03 = 0 slashed + 0.03 returned",
     "+ Held returns to zero. 41 of 41 tests pass."],
     "Conservation is read back on-chain: zero point zero eight GEN bonded, zero point zero one two five slashed, the rest returned, held at zero. Forty-one tests pass.", False,
     [("A · 0.05 GEN", [(0.0125, ORG), (0.0375, GRN)], 0.05), ("B · 0.03 GEN", [(0.03, GRN)], 0.03)]),
    ("Honest scope", ["Studionet test GEN only. Not audited.",
     "Demo evidence is synthetic, modelled on a real",
     "validator incident: priming while offline.",
     "Operator registers and triggers; it cannot alter",
     "sealed rules, evidence, verdicts or bond funds."],
     "Honest scope: Studionet test GEN, not audited, synthetic demo evidence modelled on a real priming-while-offline incident. The operator cannot alter sealed rules or verdicts.", False, None),
    ("", [], "STAKEBOND. Bond the conduct. Let consensus judge the breach. github.com/bearbaba/stakebond", True, None),
]

def dur(path):
    r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration", "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])

async def tts(text, out):
    import time
    if os.path.exists(out) and os.path.getsize(out) > 10000 and dur(out) > 1:
        return
    last = None
    for attempt in range(4):
        r = subprocess.run(["/opt/hatch/bin/tts", "--text", text, "--output", out], capture_output=True, text=True)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 10000:
            return
        last = r; print(f"tts retry {attempt+1}: {(r.stderr or r.stdout)[-200:]}"); time.sleep(6)
    raise RuntimeError(f"tts failed: {(last.stderr or last.stdout)[-300:]}")

async def main():
    segs = []
    for i, (title, body, sub, logo, bars) in enumerate(SCENES):
        fr = frame(i, title, body, sub, logo, bars)
        audio = os.path.join(WORK, f"audio{i}.mp3")
        await tts(sub, audio)
        d = dur(audio) + 1.6
        seg = os.path.join(WORK, f"seg{i}.mp4")
        subprocess.run(["ffmpeg", "-y", "-loop", "1", "-i", fr, "-i", audio, "-t", str(d),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-shortest", seg],
                       check=True, capture_output=True)
        segs.append(seg); print(f"scene {i}: {d:.1f}s")
    lst = os.path.join(WORK, "list.txt")
    open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    out = os.path.join(ROOT, "demo-video.mp4")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True, capture_output=True)
    total = dur(out)
    print("video:", out, "duration:", total, "size:", os.path.getsize(out))
    for t, name in [(2, "video-check-open"), (total*0.4, "video-check-verdict1"), (total*0.62, "video-check-guards"), (max(total-4, 1), "video-check-close")]:
        subprocess.run(["ffmpeg", "-y", "-ss", str(t), "-i", out, "-frames:v", "1",
                        os.path.join(ROOT, "screenshots", f"{name}.png")], check=True, capture_output=True)
        print("check frame:", name, "at", round(t, 1))

if __name__ == "__main__":
    asyncio.run(main())
