"""Assemble a mixed episode from <lang>.plan.json.
usage: montage_mixed.py <lang> <cards_dir> <out.mp4>
avatar windows -> cut from <lang>.cam{A,B,C}.mp4 at their offset (video only)
card windows   -> the chapter card, still, fade in/out
broll windows  -> the chapter card with a slow Ken Burns zoom
audio          -> the original master <lang>.mp3 for the whole timeline, then a 4 s end card.
"""
import json, subprocess, sys

lang, cards, out = sys.argv[1:4]
D = "/tmp/claude-0/-home-user-oulbig-catalogue/519a55a4-4db2-5735-9e98-560645406b4f/scratchpad/ep2-fren"
P = json.load(open(f"{D}/{lang}.plan.json"))
FPS, END = 25, 4.0


def run(a):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *a], check=True)


enc = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-an"]
parts = []
for i, w in enumerate(P["plan"]):
    d = round(w["end"] - w["start"], 3)
    p = f"{D}/{lang}_part{i:03d}.mp4"
    if w["kind"] == "avatar":
        run(["-ss", str(w["offset"]), "-t", str(d), "-i", f"{D}/{lang}.cam{w['cam']}.mp4",
             "-vf", f"scale=1920:1080,setsar=1,fps={FPS}", *enc, p])
    elif w["kind"] == "card":
        run(["-loop", "1", "-t", str(d), "-i", f"{cards}/card{w['card']:02d}.png",
             "-vf", f"scale=1920:1080,setsar=1,fps={FPS},fade=t=in:st=0:d=0.3", *enc, p])
    else:  # broll: slow zoom on the card image
        frames = max(1, int(d * FPS))
        run(["-loop", "1", "-i", f"{cards}/card{w['card']:02d}.png",
             "-vf", f"scale=2400:-2,zoompan=z='min(1+0.0006*on,1.25)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
                    f":d={frames}:s=1920x1080:fps={FPS},setsar=1",
             "-frames:v", str(frames), *enc, p])
    parts.append(p)

n_cards = max(w.get("card", 0) for w in P["plan"])
end_card = f"{cards}/card{n_cards + 1:02d}.png"
pe = f"{D}/{lang}_part_end.mp4"
run(["-loop", "1", "-t", str(END), "-i", end_card, "-vf", f"scale=1920:1080,setsar=1,fps={FPS},fade=t=in:st=0:d=0.5", *enc, pe])
parts.append(pe)
open(f"{D}/{lang}_concat.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
total = P["total"]
run(["-f", "concat", "-safe", "0", "-i", f"{D}/{lang}_concat.txt", "-i", f"{D}/{lang}.mp3",
     "-filter_complex", f"[1:a]apad=pad_dur={END},afade=t=out:st={total + END - 1.5}:d=1.5[a]",
     "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
print("ok", out, "end card", end_card)
