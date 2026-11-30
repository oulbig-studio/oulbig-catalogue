"""Build the mixed avatar/faceless plan for a long episode.
usage: plan_mixed.py <lang>   -> writes <lang>.plan.json and <lang>.cam{A,B,C}.mp3
Chapters are located in the Whisper transcript by phrase; avatar windows follow each chapter card.
"""
import json, re, subprocess, sys, unicodedata

lang = sys.argv[1]
D = "/tmp/claude-0/-home-user-oulbig-catalogue/519a55a4-4db2-5735-9e98-560645406b4f/scratchpad/ep2-fren"
segs = json.load(open(f"{D}/{lang}.segs.json"))
total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                       "-of", "csv=p=0", f"{D}/{lang}.mp3"]).decode())

PHRASES = {
    "fr": ["mensonge de la volont", "les six sources", "premier levier", "deuxi[eè]me levier", "troisi[eè]me levier",
           "quatri[eè]me levier", "cinqui[eè]me levier", "sixi[eè]me levier", "scientifique de toi", "[ée]tape 1",
           "[ée]tape 2", "[ée]tape 3", "[ée]tape 4", "le test d.endurance", "alors [ée]coute-moi bien"],
    "en": ["the lie of willpower", "the six sources", "first lever", "second lever", "third lever", "fourth lever",
           "fifth lever", "sixth lever", "become your own scientist", "step one", "step two", "step three",
           "step four", "the endurance test", "so listen to me carefully"],
}[lang]


def norm(s):
    return unicodedata.normalize("NFC", s.lower())


def find(pat, after):
    for s in segs:
        if s["end"] <= after:
            continue
        m = re.search(pat, norm(s["text"]))
        if m:
            frac = m.start() / max(1, len(s["text"]))
            return round(s["start"] + frac * (s["end"] - s["start"]), 2)
    raise SystemExit(f"not found: {pat}")


starts, t = [], 0.0
for p in PHRASES:
    t = find(p, t)
    starts.append(t)
print("chapters:", starts)

CARD, AV, INTRO_AV, OUTRO_AV = 3.5, 7.0, 35.0, 30.0
windows = []  # (start, end, kind, extra)
windows.append((0.0, INTRO_AV, "avatar", None))
cuts = starts + [total]
first_card_start = starts[0]
if INTRO_AV < first_card_start:
    windows.append((INTRO_AV, first_card_start, "broll", 1))  # intro b-roll on card 1 image
for i, s in enumerate(starts):
    nxt = cuts[i + 1]
    card_no = i + 2
    c_end = min(s + CARD, nxt)
    windows.append((s, c_end, "card", card_no))
    is_last = i == len(starts) - 1
    if is_last:
        av_start = max(c_end, total - OUTRO_AV)
        if av_start > c_end:
            windows.append((c_end, av_start, "broll", card_no))
        windows.append((av_start, total, "avatar", None))
    else:
        a_end = min(c_end + AV, nxt)
        if a_end > c_end + 2:
            windows.append((c_end, a_end, "avatar", None))
        else:
            a_end = c_end
        if nxt > a_end:
            windows.append((a_end, nxt, "broll", card_no))

cams = "ABC"
plan, offs, k = [], {c: 0.0 for c in cams}, 0
for (a, b, kind, extra) in windows:
    item = {"start": round(a, 3), "end": round(b, 3), "kind": kind}
    if kind == "avatar":
        cam = cams[k % 3]; k += 1
        item.update(cam=cam, offset=round(offs[cam], 3))
        offs[cam] += b - a
    else:
        item["card"] = extra
    plan.append(item)
json.dump({"total": total, "chapters": starts, "plan": plan}, open(f"{D}/{lang}.plan.json", "w"), indent=1)
av = sum(x["end"] - x["start"] for x in plan if x["kind"] == "avatar")
print(f"avatar seconds: {av:.1f} of {total:.1f} ({100*av/total:.0f}%)", {c: round(v, 1) for c, v in offs.items()})

# per-camera audio = concatenation of that camera's avatar slices of the master audio
for cam in cams:
    sl = [x for x in plan if x.get("cam") == cam]
    fc = "".join(f"[0:a]atrim={x['start']}:{x['end']},asetpts=PTS-STARTPTS[a{i}];" for i, x in enumerate(sl))
    fc += "".join(f"[a{i}]" for i in range(len(sl))) + f"concat=n={len(sl)}:v=0:a=1[o]"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", f"{D}/{lang}.mp3",
                    "-filter_complex", fc, "-map", "[o]", "-c:a", "libmp3lame", "-b:a", "192k",
                    f"{D}/{lang}.cam{cam}.mp3"], check=True)
print("ok")
