"""Build a HyperFrames project from the cut: footage, cut sound, word-timed captions, lower third, end card.

Usage:
    python make_project.py WORK/cut/cut_plan.json --out WORK/video
        [--audio WORK/cut/cut_audio.clean.wav] [--captions WORK/cut/cut_words.json]
        [--lower-third "Name" "Title"] [--end-card "Call to action"] [--end-screen] [--disclosure "..."] [--logo logo.png]
        [--size 1920x1080] [--range START END] [--fit cover|contain]
        [--calling-card "Content/Brand/Video Look/calling-card.json"] [--full-video "Long video title"]

--end-screen makes the last 20 s of a long-form the YouTube end screen, inside the exported video: the
member keeps talking, shrunk into a frame on the left; on the right "Watch this video" (or the --end-card
text), an empty slot where YouTube shows the next video, their name and contact lines (from
--calling-card), and a round slot for the subscribe element. Under 25 s of footage it is added after the
cut instead, with their photo in the frame. Long-form only.
--calling-card ends a short or reel on the member's calling card (4 s): round photo, name, title, contact
pills, brokerage logo. The JSON holds photo, name, title, lines (list), logo, handle, and
layout ("separate", the default, or "combined": the watch line sits on the calling card itself); paths are relative to
the JSON file. --full-video "Title" puts a "Watch the full video on YouTube" card (3.5 s) before it, for a
short cut from a long video. Shorts only; the YouTube end screen is for long-form.
--range START END takes one part of the cut (seconds on the cut timeline): use it with --size 1080x1920
for a short. --fit contain keeps the whole picture (screen shares); cover fills the frame (talking head).
The raw files are hard-linked into assets/ when the disk allows, otherwise copied. Nothing is rendered.
Then, in the project: npx --yes hyperframes@latest lint, then preview.
"""
from __future__ import annotations

import argparse
import html
import os
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import read_json, write_json  # noqa: E402

LOOK = Path(__file__).resolve().parent.parent / "references" / "look" / "look.css"
END_SECONDS = 4.0
CARD_SECONDS, FULL_SECONDS = 4.0, 3.5


def link_asset(src: Path, assets: Path) -> str:
    assets.mkdir(parents=True, exist_ok=True)
    dst = assets / src.name
    if not dst.exists():
        try:
            os.link(src, dst)  # same drive: no extra space
        except OSError:
            shutil.copy2(src, dst)
    return f"assets/{dst.name}"


def caption_groups(words: list[dict], max_words: int = 5) -> list[list[dict]]:
    groups, cur = [], []
    for w in words:
        if cur and (len(cur) >= max_words or w["start"] - cur[-1]["end"] > 0.5
                    or cur[-1]["text"][-1:] in ".?!,"):
            groups.append(cur)
            cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    return groups


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--audio", type=Path)
    ap.add_argument("--captions", type=Path)
    ap.add_argument("--lower-third", nargs=2, metavar=("NAME", "TITLE"))
    ap.add_argument("--end-card")
    ap.add_argument("--end-screen", action="store_true")
    ap.add_argument("--disclosure", default="")
    ap.add_argument("--logo", type=Path)
    ap.add_argument("--size", default="1920x1080")
    ap.add_argument("--range", nargs=2, type=float, metavar=("START", "END"))
    ap.add_argument("--fit", choices=["cover", "contain"], default="cover")
    ap.add_argument("--calling-card", type=Path)
    ap.add_argument("--full-video")
    a = ap.parse_args()
    if a.full_video and not a.calling_card:
        sys.exit("--full-video goes with --calling-card.")

    plan = read_json(a.plan)
    w, h = (int(x) for x in a.size.lower().split("x"))
    vertical = h > w
    total = plan[-1]["at"] + plan[-1]["out"] - plan[-1]["in"]
    r0, r1 = a.range if a.range else (0.0, total)
    if not (0 <= r0 < r1 <= total + 0.01):
        sys.exit(f"--range must be inside the cut (0 to {total:.2f}s).")
    audio = a.audio or a.plan.with_name("cut_audio.wav")
    if not audio.exists():
        sys.exit(f"Not found: {audio}")

    a.out.mkdir(parents=True, exist_ok=True)
    assets = a.out / "assets"
    shutil.copy2(LOOK, a.out / "look.css")
    clips = []
    for i, seg in enumerate(plan):
        s, e = seg["at"], seg["at"] + seg["out"] - seg["in"]
        if e <= r0 or s >= r1:
            continue
        cs, ce = max(s, r0), min(e, r1)
        src = link_asset(Path(seg["file"]), assets)
        clips.append(f'      <video id="v{i}" class="seg" src="{src}" muted data-start="{cs - r0:.3f}" '
                     f'data-duration="{ce - cs:.3f}" data-media-start="{seg["in"] + cs - s:.3f}" '
                     f'data-track-index="0"></video>')
    length = r1 - r0
    talk = a.end_screen and length >= 25  # the member keeps talking, framed left, through the last 20 s
    end = 0.0 if talk else (20.0 if a.end_screen else END_SECONDS) if (a.end_card or a.end_screen) else 0.0
    end_at, end_dur = (length - 20, 20.0) if talk else (length, end)
    combined = bool(a.calling_card) and read_json(a.calling_card).get("layout") == "combined"
    full = FULL_SECONDS if a.full_video and not combined else 0.0
    card_at = length + end + full
    card = bool(a.calling_card) and not a.end_screen  # long-form puts the contact info on the end screen
    dur = length + end + full + (CARD_SECONDS if card else 0.0)
    aud = link_asset(audio, assets)
    clips.append(f'      <audio id="cut-audio" src="{aud}" data-start="0" data-duration="{length:.3f}" '
                 f'data-media-start="{r0:.3f}" data-track-index="1" data-volume="1"></audio>')

    js = []
    if a.captions:
        words = [dict(x, start=x["start"] - r0, end=x["end"] - r0) for x in read_json(a.captions)
                 if x["start"] >= r0 and x["end"] <= r1]
        groups = caption_groups(words)
        for gi, g in enumerate(groups):
            start = g[0]["start"]
            nxt = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else length
            stop = min(g[-1]["end"] + 0.6, nxt)
            spans = "".join(f'<span class="w"><span>{html.escape(x["text"])}</span>'
                            f'<span class="h" id="c{gi}_{k}">{html.escape(x["text"])}</span></span>'
                            for k, x in enumerate(g))
            clips.append(f'      <div id="cap{gi}" class="cap clip" data-start="{start:.3f}" data-duration="{stop - start:.3f}" '
                         f'data-track-index="3">{spans}</div>')
            for k, x in enumerate(g):
                off = g[k + 1]["start"] if k + 1 < len(g) else stop
                js.append(f'tl.set("#c{gi}_{k}",{{opacity:1}},{x["start"]:.3f});'
                          f'tl.set("#c{gi}_{k}",{{opacity:0}},{off:.3f});')
    if a.lower_third and length > 7:
        n, t = (html.escape(x) for x in a.lower_third)
        clips.append(f'      <div id="lt" class="lt clip" data-start="1" data-duration="5.5" data-track-index="4">'
                     f'<div class="name">{n}</div><div class="title">{t}</div></div>')
        js.append('tl.fromTo("#lt",{opacity:0,x:-40},{opacity:1,x:0,duration:0.35},1);'
                  'tl.to("#lt",{opacity:0,duration:0.25},6.2);')
    if a.end_screen:
        e = html.escape
        cc = read_json(a.calling_card) if a.calling_card else {}
        photo = (f'<img src="{link_asset(a.calling_card.parent / cc["photo"], assets)}" alt="">'
                 if cc.get("photo") and not talk else "")
        lines = "".join(f'<div class="line">{e(x)}</div>' for x in cc.get("lines", []))
        logo = f'<img class="logo" src="{link_asset(a.logo, assets)}" alt="">' if a.logo else ""
        clips.append(f'      <div id="end" class="endscreen clip" data-start="{end_at:.3f}" data-duration="{end_dur}" '
                     f'data-track-index="5"><div class="frame">{photo}</div><div class="side">'
                     f'<div class="kicker">{e(a.end_card or "Watch this video")}</div><div class="slot-video"></div>'
                     f'<div class="name">{e(cc.get("name", ""))}</div>{lines}</div><div class="slot-sub"></div>{logo}'
                     f'<div class="disc">{e(a.disclosure)}</div></div>')
        js.append(f'tl.set("#root",{{background:"var(--brand)"}},{end_at:.3f});'
                  f'tl.fromTo("#end",{{opacity:0}},{{opacity:1,duration:0.5}},{end_at + 0.2:.3f});'
                  f'tl.from("#end .side > *",{{x:60,opacity:0,duration:0.4,stagger:0.1}},{end_at + 0.4:.3f});')
        if talk:
            # transforms only (seek-safe): scale to the frame's height, crop the sides, move into the frame (look.css)
            js.append(f'tl.fromTo(".seg",{{xPercent:0,scale:1,clipPath:"inset(0% 0% 0% 0% round 0px)"}},'
                      f'{{xPercent:-23,scale:0.66,clipPath:"inset(0% 16.67% 0% 16.67% round 36px)",'
                      f'duration:0.6,ease:"power2.inOut"}},{end_at:.3f});')
    elif a.end_card:
        logo = f'<img src="{link_asset(a.logo, assets)}" alt="">' if a.logo else ""
        clips.append(f'      <div id="end" class="end clip" data-start="{length:.3f}" '
                     f'data-duration="{end}" data-track-index="5">{logo}<div class="cta">{html.escape(a.end_card)}</div>'
                     f'<div class="disc">{html.escape(a.disclosure)}</div></div>')
        js.append(f'tl.fromTo("#end",{{opacity:0}},{{opacity:1,duration:0.4}},{length:.3f});')

    if a.full_video and not combined:
        e = html.escape
        handle = e(read_json(a.calling_card).get("handle", ""))
        clips.append(f'      <div id="full" class="full clip" data-start="{card_at - full:.3f}" data-duration="{full}" '
                     f'data-track-index="5"><div class="yt"></div><div class="kicker">Watch the full video on YouTube</div>'
                     f'<div class="vt">{e(a.full_video)}</div><div class="handle">{handle}</div></div>')
        js.append(f'tl.fromTo("#full",{{opacity:0,scale:1.04}},{{opacity:1,scale:1,duration:0.35}},{card_at - full:.3f});'
                  f'tl.from("#full .vt",{{y:40,opacity:0,duration:0.4}},{card_at - full + 0.2:.3f});')
    if card:
        cc, base, e = read_json(a.calling_card), a.calling_card.parent, html.escape
        img = lambda k, c: f'<img class="{c}" src="{link_asset(base / cc[k], assets)}" alt="">' if cc.get(k) else ""
        pills = "".join(f'<div class="pill">{e(x)}</div>' for x in cc.get("lines", []))
        watch = (f'<div class="watch"><div class="kicker">Watch the full video on YouTube</div>'
                 f'<div class="vt">{e(a.full_video)}</div></div>') if combined and a.full_video else ""
        clips.append(f'      <div id="card" class="card clip" data-start="{card_at:.3f}" data-duration="{CARD_SECONDS}" '
                     f'data-track-index="6">{watch}{img("photo", "photo")}<div class="name">{e(cc.get("name", ""))}</div>'
                     f'<div class="title">{e(cc.get("title", ""))}</div><div class="pills">{pills}</div>'
                     f'{img("logo", "logo")}</div>')
        js.append(f'tl.fromTo("#card",{{opacity:0}},{{opacity:1,duration:0.3}},{card_at:.3f});'
                  f'tl.from("#card .photo",{{scale:0.6,opacity:0,duration:0.4,ease:"back.out(1.7)"}},{card_at + 0.1:.3f});'
                  f'tl.from("#card .pill",{{x:-60,opacity:0,duration:0.3,stagger:0.12}},{card_at + 0.4:.3f});')

    scale = "" if not vertical else ":root{--cap-size:72px}"
    page = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={w}, height={h}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script>
    <link rel="stylesheet" href="look.css" />
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {w}px; height: {h}px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
      .seg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: {a.fit}; }}
      {scale}
    </style>
  </head>
  <body>
    <div id="root" class="{'vertical' if vertical else 'wide'}" data-composition-id="main" data-start="0"
         data-duration="{dur:.3f}" data-width="{w}" data-height="{h}">
{chr(10).join(clips)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {''.join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (a.out / "index.html").write_text(page, encoding="utf-8")
    write_json(a.out / "hyperframes.json", {"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
                                             "paths": {"assets": "assets"}, "media": {"autoProxy": True}})
    print(f"HyperFrames project ({w}x{h}, {dur:.1f}s) -> {a.out}")


if __name__ == "__main__":
    main()
