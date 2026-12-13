#!/usr/bin/env python3
"""Builds 복 배달 특공대 (New Year greeting, vertical): index.html and assets/mix.wav.

Shots are (clip, media_in, media_out, playback_rate). Sound cues and captions are given in
the clip's own media time, so retiming a shot moves everything attached to it.
MAYOR=<file> swaps the temporary TTS for the mayor's own recording.
"""
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
AUD = ROOT / "gen" / "audio"

SHOTS = [
    ("b1", 2.4, 4.4, 1.0),   # collar + ceramic bolo tie
    ("b2", 1.5, 4.0, 1.0),   # crate of pouches, salute
    ("b3", 0.8, 3.3, 1.0),   # heroic walk
    ("b4", 0.8, 4.5, 1.0),   # bus stop: card flick
    ("b5", 0.3, 4.8, 1.4),   # ice: sand
    ("b6", 0.8, 4.3, 1.2),   # market: tangerine tower
    ("b7", 0.0, 4.6, 1.25),  # playground: balloon
    ("b8", 0.8, 4.8, 1.25),  # pottery: teacup
    ("b9", 0.0, 4.5, 1.15),  # twist: squad member gets helped
    ("b10", 0.8, 4.0, 1.0),  # grandma reads the note
    ("b11", 0.0, 5.0, 0.7),  # hill at sunset, fourth member
]
# (clip, media time, sound, gain)
CUES = [
    ("b3", 2.6, "sfx/swish.wav", 0.6),
    ("b4", 1.0, "sfx/swish.wav", 0.5),
    ("b4", 4.0, "sfx/ting.wav", 0.8),
    ("b5", 0.9, "sfx/swish.wav", 0.4),
    ("b5", 4.5, "sfx/ting.wav", 0.8),
    ("b6", 3.5, "sfx/ting.wav", 0.8),
    ("b7", 3.6, "sfx/ting.wav", 0.8),
    ("b8", 3.0, "sfx/ting.wav", 0.8),
    ("b9", 2.7, "sfx/ting.wav", 0.9),
    ("b10", 1.6, "sfx/ting.wav", 0.6),
]
MAYOR_AT = ("b11", 0.6)  # media time in b11 where the line starts
TOTAL_TAIL = 0.0


def timeline():
    t, out = 0.0, {}
    for clip, a, b, r in SHOTS:
        d = (b - a) / r
        out[clip] = (t, d, a, r)
        t += d
    return out, t


def at(tl, clip, m):
    s, d, a, r = tl[clip]
    return s + (m - a) / r


def main():
    tl, total = timeline()
    total = round(total + TOTAL_TAIL, 2)
    mayor_t = at(tl, *MAYOR_AT)
    end_t = mayor_t + 1.4
    videos = []
    for i, (clip, a, b, r) in enumerate(SHOTS):
        s, d, _, _ = tl[clip]
        rate = f' data-playback-rate="{r}"' if r != 1.0 else ""
        videos.append(
            f'      <video id="shot-{clip}" class="clip" src="assets/{clip}.mp4" muted playsinline data-start="{s:.3f}" '
            f'data-duration="{d:.3f}" data-media-start="{a}"{rate} data-track-index="{i % 2}"></video>'
        )
    title_s = tl["b3"][0] + 0.2
    note_s = tl["b10"][0] + 0.9
    help_s = tl["b9"][0] + 0.3
    html = f"""<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>복 배달 특공대</title>
    <script src="gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Black Han Sans"; src: url("fonts/black-han-sans-latin-400-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2190-21FF; }}
      @font-face {{ font-family: "Black Han Sans"; src: url("fonts/black-han-sans-korean-400-normal.woff2") format("woff2"); unicode-range: U+1100-11FF, U+3130-318F, U+AC00-D7AF; }}
      @font-face {{ font-family: "Noto Sans KR"; font-weight: 500; src: url("fonts/noto-sans-kr-latin-500-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2190-21FF; }}
      @font-face {{ font-family: "Noto Sans KR"; font-weight: 500; src: url("fonts/noto-sans-kr-korean-500-normal.woff2") format("woff2"); unicode-range: U+1100-11FF, U+3130-318F, U+AC00-D7AF; }}
      @font-face {{ font-family: "Noto Sans KR"; font-weight: 800; src: url("fonts/noto-sans-kr-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2190-21FF; }}
      @font-face {{ font-family: "Noto Sans KR"; font-weight: 800; src: url("fonts/noto-sans-kr-korean-800-normal.woff2") format("woff2"); unicode-range: U+1100-11FF, U+3130-318F, U+AC00-D7AF; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000; font-family: "Noto Sans KR", sans-serif; color: #fff; }}
      video.clip {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      .ov {{ position: absolute; }}
      .c {{ left: 120px; width: 768px; text-align: center; }}
      .tag {{ display: inline-block; padding: 10px 30px; border-radius: 14px; background: #d8262b; color: #fff; font-family: "Black Han Sans", sans-serif; box-shadow: 0 8px 24px rgba(0,0,0,.35); }}
      #title {{ top: 1080px; font-size: 76px; }}
      #title small {{ display: block; font-family: "Noto Sans KR", sans-serif; font-weight: 800; font-size: 30px; letter-spacing: 12px; margin-bottom: 14px; text-shadow: 0 2px 10px rgba(0,0,0,.8); }}
      #help {{ top: 360px; font-size: 46px; font-weight: 800; text-shadow: 0 3px 14px rgba(0,0,0,.85); }}
      #note {{ top: 640px; left: 240px; width: 540px; padding: 26px 20px; background: #fffaf0; color: #7a1d1d; border-radius: 10px; text-align: center; font-family: "Black Han Sans", sans-serif; font-size: 52px; box-shadow: 0 16px 40px rgba(0,0,0,.4); }}
      #mline {{ top: 760px; font-size: 46px; line-height: 1.4; font-weight: 800; text-shadow: 0 3px 14px rgba(0,0,0,.9); }}
      #end1 {{ top: 420px; font-size: 62px; font-weight: 800; text-shadow: 0 3px 16px rgba(0,0,0,.8); }}
      #end2 {{ top: 510px; font-size: 84px; line-height: 1.15; font-family: "Black Han Sans", sans-serif; text-shadow: 0 4px 20px rgba(0,0,0,.8); }}
      #end2 span {{ color: #ffd38a; }}
      #endtag {{ top: 735px; font-size: 44px; font-weight: 800; color: #ffe2b0; text-shadow: 0 2px 10px rgba(0,0,0,.8); }}
      #endshade {{ left: 0; top: 0; width: 1080px; height: 1000px; background: linear-gradient(180deg, rgba(10,6,20,.65) 0%, rgba(10,6,20,.45) 55%, rgba(10,6,20,0) 100%); }}
      #logo {{ left: 444px; top: 1010px; width: 192px; filter: drop-shadow(0 2px 10px rgba(0,0,0,.7)); }}
      #ainote {{ top: 1150px; font-size: 28px; font-weight: 500; color: rgba(255,255,255,.85); text-shadow: 0 2px 8px rgba(0,0,0,.8); }}
    </style>
  </head>
  <body>
    <!-- Generated by build.py. AI-generated picture (Higgsfield: GPT Image keyframes, Seedance 2.5 clips);
         score ElevenLabs Music; cameo line is temporary TTS until the mayor's recording arrives. -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{chr(10).join(videos)}
      <div id="title" class="ov c clip" data-start="{title_s:.2f}" data-duration="2.3" data-track-index="2"><small>OPERATION</small><span class="tag">작전명: 복 배달</span></div>
      <div id="help" class="ov c clip" data-start="{help_s:.2f}" data-duration="2.6" data-track-index="2">…어? 이번엔 우리가?</div>
      <div id="note" class="ov clip" data-start="{note_s:.2f}" data-duration="{tl['b10'][1] - 0.9:.2f}" data-track-index="3">새해 복 많이 받으세요</div>
      <div id="mline" class="ov c clip" data-start="{mayor_t:.2f}" data-duration="3.2" data-track-index="2">다들 수고했어요.<br />새해 복 많이 받으세요.</div>
      <div id="endshade" class="ov clip" data-start="{end_t + 1.4:.2f}" data-duration="{total - end_t - 1.4:.2f}" data-track-index="9"></div>
      <div id="end1" class="ov c clip" data-start="{end_t + 1.6:.2f}" data-duration="{total - end_t - 1.6:.2f}" data-track-index="3">복은 돌고 돕니다</div>
      <div id="end2" class="ov c clip" data-start="{end_t + 2.0:.2f}" data-duration="{total - end_t - 2.0:.2f}" data-track-index="4"><span>2027</span><br />새해 복 많이 받으세요</div>
      <div id="endtag" class="ov c clip" data-start="{end_t + 2.3:.2f}" data-duration="{total - end_t - 2.3:.2f}" data-track-index="5">#이천시</div>
      <img id="logo" class="ov clip" src="assets/icheon-logo-dark.png" alt="이천시" data-start="{end_t + 2.3:.2f}" data-duration="{total - end_t - 2.3:.2f}" data-track-index="6" />
      <div id="ainote" class="ov c clip" data-start="{end_t + 2.3:.2f}" data-duration="{total - end_t - 2.3:.2f}" data-track-index="7">이 영상은 생성형 AI로 제작되었습니다.</div>
      <audio id="soundtrack" src="assets/mix.wav" data-start="0" data-duration="{total - 0.06:.2f}" data-track-index="8"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const pop = (sel, t, d) => {{
        tl.fromTo(sel, {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }}, t);
        if (d) tl.to(sel, {{ opacity: 0, duration: 0.2 }}, t + d - 0.2);
      }};
      pop("#title", {title_s:.2f}, 2.3);
      pop("#help", {help_s:.2f}, 2.6);
      tl.fromTo("#note", {{ opacity: 0, scale: 0.6, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.4, ease: "back.out(2)" }}, {note_s:.2f});
      pop("#mline", {mayor_t:.2f}, 3.2);
      tl.fromTo("#endshade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, {end_t + 1.4:.2f});
      pop("#end1", {end_t + 1.6:.2f}, 0);
      tl.fromTo("#end2", {{ opacity: 0, scale: 1.15 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }}, {end_t + 2.0:.2f});
      tl.fromTo("#endtag, #logo, #ainote", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {end_t + 2.3:.2f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (ROOT / "index.html").write_text(html)

    mayor = os.environ.get("MAYOR", str(AUD / "mayorTTS1.mp3"))
    ins = ["-i", str(AUD / "musicA.mp3"), "-i", mayor]
    f = (f"[0:a]atempo=0.85,aformat=sample_rates=48000:channel_layouts=stereo,"
         f"volume=eval=frame:volume='0.8-0.45*between(t,{mayor_t - 0.2:.2f},{mayor_t + 3.4:.2f})',"
         f"afade=t=out:st={total - 1.2:.2f}:d=1.2[m];"
         f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.6,adelay={int(mayor_t * 1000)}|{int(mayor_t * 1000)}[v];")
    labels = "[m][v]"
    for k, (clip, m, snd, g) in enumerate(CUES):
        ins += ["-i", str(AUD / snd)]
        ms = int(at(tl, clip, m) * 1000)
        f += f"[{k + 2}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g},adelay={ms}|{ms}[c{k}];"
        labels += f"[c{k}]"
    f += f"{labels}amix=inputs={len(CUES) + 2}:normalize=0,alimiter=limit=0.95,loudnorm=I=-15:TP=-1.5:LRA=11,apad,atrim=0:{total}[out]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", f, "-map", "[out]", "-ar", "48000",
                    str(ROOT / "assets" / "mix.wav")], check=True)
    print(f"built: total {total}s, mayor line at {mayor_t:.2f}s")


if __name__ == "__main__":
    main()
