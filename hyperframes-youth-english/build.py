#!/usr/bin/env python3
"""Builds the 2026 Icheon youth TOEIC & OPIC recruitment reel (1080x1920).

Writes index.html plus one sub-composition per scene into compositions/.
Scene cuts sit on beats of the 127 BPM bed (assets/audio/music.mp3, shared with the
AI coding promo). Edit the SCENES text here and re-run; do not hand-edit the output.
"""
from pathlib import Path

ROOT = Path(__file__).parent
BEAT = 60 / 127
# (id, beats) in play order; the last scene runs to TOTAL.
CUTS = [("hook", 6), ("title", 9), ("sched", 13), ("feat", 7), ("apply", None)]
TOTAL = 22.5

FONTS = """
@font-face { font-family: "Black Han Sans"; src: url("fonts/black-han-sans-latin-400-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2190-21FF; }
@font-face { font-family: "Black Han Sans"; src: url("fonts/black-han-sans-korean-400-normal.woff2") format("woff2"); unicode-range: U+1100-11FF, U+3130-318F, U+AC00-D7AF; }
@font-face { font-family: "Noto Sans KR"; font-weight: 500; src: url("fonts/noto-sans-kr-latin-500-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2190-21FF; }
@font-face { font-family: "Noto Sans KR"; font-weight: 500; src: url("fonts/noto-sans-kr-korean-500-normal.woff2") format("woff2"); unicode-range: U+1100-11FF, U+3130-318F, U+AC00-D7AF; }
@font-face { font-family: "Noto Sans KR"; font-weight: 800; src: url("fonts/noto-sans-kr-latin-800-normal.woff2") format("woff2"); unicode-range: U+0000-00FF, U+2190-21FF; }
@font-face { font-family: "Noto Sans KR"; font-weight: 800; src: url("fonts/noto-sans-kr-korean-800-normal.woff2") format("woff2"); unicode-range: U+1100-11FF, U+3130-318F, U+AC00-D7AF; }
#root { position: absolute; inset: 0; overflow: hidden; font-family: "Noto Sans KR", sans-serif; color: #fff;
  background: radial-gradient(circle at 50% 28%, #1c3a8a 0%, #11265f 55%, #0a173d 100%); }
.bhs { font-family: "Black Han Sans", sans-serif; font-weight: 400; }
.lime { color: #c9e83c; } .coral { color: #ff5c5c; }
.grid { position: absolute; inset: 0; opacity: .08;
  background-image: linear-gradient(rgba(255,255,255,.6) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.6) 1px, transparent 1px);
  background-size: 90px 90px; }
.c { position: absolute; left: 120px; width: 768px; text-align: center; }
.chev { position: absolute; height: 120px; background: #c9e83c; color: #0b1a45;
  clip-path: polygon(0 0, 92% 0, 100% 50%, 92% 100%, 0 100%, 7% 50%);
  display: flex; align-items: center; justify-content: center; }
"""

ICON_HEAD = '<svg viewBox="0 0 24 24" width="84" height="84" fill="none" stroke="#c9e83c" stroke-width="2.2" stroke-linecap="round"><path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="2.5" y="14" width="5" height="7" rx="2"/><rect x="16.5" y="14" width="5" height="7" rx="2"/></svg>'
ICON_BOOK = '<svg viewBox="0 0 24 24" width="84" height="84" fill="none" stroke="#c9e83c" stroke-width="2.2" stroke-linejoin="round"><path d="M2 5c3-1.5 6.5-1.5 10 1 3.5-2.5 7-2.5 10-1v14c-3-1.5-6.5-1.5-10 1-3.5-2.5-7-2.5-10-1z"/><path d="M12 6v14"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" width="84" height="84" fill="none" stroke="#c9e83c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M7 12.5l3.2 3.2L17 9"/></svg>'

SCENES = {}

DECO = ("""
#root { background: none; }
.mq { position: absolute; left: 0; white-space: nowrap; font-family: "Black Han Sans", sans-serif; font-size: 190px; line-height: 1;
  color: transparent; -webkit-text-stroke: 3px rgba(201,232,60,.22); }
#m1 { top: 1440px; } #m2 { top: 1650px; -webkit-text-stroke-color: rgba(255,255,255,.12); }
""", """
<div id="m1" class="mq">TOEIC · OPIC · TOEIC · OPIC · TOEIC · OPIC · TOEIC · OPIC ·</div>
<div id="m2" class="mq">2주 완성 · 2주 완성 · 2주 완성 · 2주 완성 · 2주 완성 ·</div>
""", """
tl.fromTo("#m1", { x: 0 }, { x: -1600, duration: DUR, ease: "none" }, 0);
tl.fromTo("#m2", { x: -1600 }, { x: 0, duration: DUR, ease: "none" }, 0);
""")

SCENES["hook"] = ("""
#h-l1 { top: 470px; font-size: 104px; line-height: 1; }
#h-l1 span, #h-l2 span { display: inline-block; }
#h-l2 { top: 620px; font-size: 176px; line-height: 1.05; }
#h-bar { position: absolute; left: 190px; top: 1010px; width: 628px; height: 26px; background: #c9e83c; transform-origin: left center; }
.bub { position: absolute; padding: 14px 30px; border-radius: 36px; font-size: 44px; font-weight: 800; }
.bub:after { content: ""; position: absolute; bottom: -22px; left: 46px; border: 14px solid transparent; border-top: 18px solid currentColor; }
#b1 { left: 130px; top: 310px; background: #fff; color: #11265f; }
#b1:after { border-top-color: #fff; }
#b2 { left: 660px; top: 1110px; background: #ff5c5c; color: #fff; }
#b2:after { border-top-color: #ff5c5c; left: auto; right: 46px; }
#b3 { left: 140px; top: 1110px; background: #c9e83c; color: #11265f; }
#b3:after { border-top-color: #c9e83c; }
""", """
<div class="grid"></div>
<div id="b1" class="bub">Hello!</div>
<div id="b2" class="bub">990</div>
<div id="b3" class="bub">IM2 → AL</div>
<div id="h-l1" class="c bhs"><span>토익</span> <span class="coral">오픽</span> <span>공부,</span></div>
<div id="h-l2" class="c bhs"><span>이번엔</span><br /><span class="lime">제대로!</span></div>
<div id="h-bar"></div>
""", """
tl.fromTo("#h-l1 span", { opacity: 1, scale: 1.1 }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(2)", stagger: B * .5 }, 0);
tl.fromTo("#h-l2 span", { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: .3, ease: "power4.out", stagger: B * 1.5 }, 1.5 * B);
tl.fromTo("#h-bar", { scaleX: 0 }, { scaleX: 1, duration: .35, ease: "power3.out" }, 3.5 * B);
tl.fromTo(".bub", { opacity: 0, scale: 0 }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2.5)", stagger: B }, 0.2);
tl.to(".bub", { y: -18, duration: B * 2, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.0);
tl.to("#h-l1, #h-l2, #h-bar, .bub", { opacity: 0, y: -60, duration: .2, ease: "power2.in" }, DUR - .2);
""")

SCENES["title"] = ("""
#t-pill { position: absolute; left: 504px; top: 310px; transform: translateX(-50%); white-space: nowrap;
  padding: 16px 48px; border: 3px solid rgba(255,255,255,.7); border-radius: 60px; font-size: 44px; font-weight: 800; }
#t-2w { top: 420px; font-size: 168px; line-height: 1; }
#t-2w span { display: inline-block; }
#t-toeic { top: 620px; font-size: 150px; line-height: 1.02; letter-spacing: -2px; }
#t-toeic span { display: inline-block; }
#t-sub { top: 960px; font-size: 34px; line-height: 1.35; font-weight: 500; color: #9ec3ff; }
#t-chev { left: 154px; width: 700px; top: 1090px; height: 110px; font-size: 54px; }
""", """
<div class="grid"></div>
<div id="t-pill">2026 이천시 청년특강</div>
<div id="t-2w" class="c bhs"><span>2주</span> <span class="lime">완성</span></div>
<div id="t-toeic" class="c bhs"><span>TOEIC</span> <span>&amp;</span><br /><span class="coral">OPIC</span></div>
<div id="t-sub" class="c">토익·오픽 기초부터 실전까지<br />단기 집중 특강</div>
<div id="t-chev" class="chev bhs">주말 이틀이면 끝!</div>
""", """
tl.fromTo("#t-pill", { opacity: 0, y: -50 }, { opacity: 1, y: 0, duration: .3, ease: "power3.out" }, 0.05);
tl.fromTo("#t-2w span", { opacity: 0, scale: 2.2 }, { opacity: 1, scale: 1, duration: .3, ease: "power4.out", stagger: B }, B);
tl.fromTo("#t-toeic span", { opacity: 0, y: 100 }, { opacity: 1, y: 0, duration: .32, ease: "back.out(1.8)", stagger: B * .5 }, 3 * B);
tl.fromTo("#t-sub", { opacity: 0 }, { opacity: 1, duration: .4 }, 4 * B);
tl.fromTo("#t-chev", { opacity: 0, x: -900 }, { opacity: 1, x: 0, duration: .4, ease: "power3.out" }, 5 * B);
tl.to("#t-toeic", { scale: 1.04, duration: B, yoyo: true, repeat: 1, ease: "sine.inOut" }, 6 * B);
tl.to("#root > *:not(.grid)", { opacity: 0, x: -80, duration: .2, ease: "power2.in" }, DUR - .2);
""")

SCENES["sched"] = ("""
#s-head { top: 300px; font-size: 76px; }
.card { position: absolute; left: 120px; width: 768px; height: 380px; border-radius: 40px; background: rgba(255,255,255,.96); color: #11265f; overflow: hidden; }
#c1 { top: 420px; } #c2 { top: 850px; }
.card .chev { left: 0; top: 30px; width: 290px; height: 92px; font-size: 54px; }
.lv { position: absolute; left: 310px; top: 38px; font-size: 54px; font-weight: 800; }
.dt { position: absolute; left: 44px; top: 150px; font-size: 76px; letter-spacing: -2px; color: #11265f; }
.dt small { font-size: 50px; color: #5a6b99; }
.nt { position: absolute; left: 44px; top: 280px; right: 30px; font-size: 36px; font-weight: 500; color: #33456f; line-height: 1.45; }
.nt b { color: #d62f2f; font-weight: 800; }
#s-foot { top: 1570px; font-size: 44px; font-weight: 500; }
#s-foot b { color: #c9e83c; font-weight: 800; }
""", """
<div class="grid"></div>
<div id="s-head" class="c bhs">교육<span class="lime">일정</span></div>
<div id="c1" class="card">
  <div class="chev bhs">OPIC</div><div class="lv">초급반</div>
  <div class="dt bhs">12.5<small>(토)</small> · 12.6<small>(일)</small></div>
  <div class="nt"><b>✔</b> 나만의 답변 작성 &nbsp; <b>✔</b> 스피킹 연습</div>
</div>
<div id="c2" class="card">
  <div class="chev bhs">TOEIC</div><div class="lv">중급반</div>
  <div class="dt bhs">12.12<small>(토)</small> · 12.13<small>(일)</small></div>
  <div class="nt"><b>✔</b> 중급·문법 어휘 &nbsp;|&nbsp; 총 2회 · 14시간</div>
</div>
""", """
tl.fromTo("#s-head", { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: .3, ease: "power3.out" }, 0.05);
tl.fromTo("#c1", { opacity: 0, x: 1100 }, { opacity: 1, x: 0, duration: .45, ease: "power4.out" }, B);
tl.fromTo("#c1 .chev", { x: -420 }, { x: 0, duration: .35, ease: "power3.out" }, 2 * B);
tl.fromTo("#c1 .dt", { opacity: 0, scale: .7, transformOrigin: "left center" }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }, 3 * B);
tl.fromTo("#c1 .nt", { opacity: 0 }, { opacity: 1, duration: .3 }, 4 * B);
tl.fromTo("#c2", { opacity: 0, x: -1100 }, { opacity: 1, x: 0, duration: .45, ease: "power4.out" }, 5 * B);
tl.fromTo("#c2 .chev", { x: -420 }, { x: 0, duration: .35, ease: "power3.out" }, 6 * B);
tl.fromTo("#c2 .dt", { opacity: 0, scale: .7, transformOrigin: "left center" }, { opacity: 1, scale: 1, duration: .3, ease: "back.out(2)" }, 7 * B);
tl.fromTo("#c2 .nt", { opacity: 0 }, { opacity: 1, duration: .3 }, 7.5 * B);
tl.to("#root > *:not(.grid)", { opacity: 0, y: -80, duration: .2, ease: "power2.in" }, DUR - .2);
""")

SCENES["feat"] = ("""
#f-head { top: 310px; font-size: 74px; line-height: 1.2; }
.f { position: absolute; left: 120px; width: 768px; height: 240px; border-radius: 32px;
  background: rgba(255,255,255,.08); border: 3px solid rgba(201,232,60,.55); display: flex; align-items: center; gap: 36px; padding: 0 40px; }
#f1 { top: 450px; } #f2 { top: 720px; } #f3 { top: 990px; }
.f .ic { flex: none; width: 130px; height: 130px; border-radius: 50%; background: #0b1a45; display: flex; align-items: center; justify-content: center; }
.f .tx { font-size: 50px; font-weight: 800; line-height: 1.3; }
.f .tx small { display: block; font-size: 38px; font-weight: 500; color: #9ec3ff; }
""", f"""
<div class="grid"></div>
<div id="f-head" class="c bhs">기초부터 <span class="lime">실전</span>까지</div>
<div id="f1" class="f"><div class="ic">{ICON_HEAD}</div><div class="tx">LC 핵심 유형<small>& 듣기 전략</small></div></div>
<div id="f2" class="f"><div class="ic">{ICON_BOOK}</div><div class="tx">RC 문법 문제풀이<small>& 독해 전략</small></div></div>
<div id="f3" class="f"><div class="ic">{ICON_CHECK}</div><div class="tx">실전 문제 풀이<small>& 개별 피드백</small></div></div>
""", """
tl.fromTo("#f-head", { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1, duration: .3, ease: "power4.out" }, 0.05);
tl.fromTo(".f", { opacity: 0, x: 400 }, { opacity: 1, x: 0, duration: .35, ease: "power3.out", stagger: B * .8 }, B * .8);
tl.fromTo(".f .ic", { rotation: -90, scale: 0 }, { rotation: 0, scale: 1, duration: .35, ease: "back.out(2)", stagger: B * .8 }, B * .8 + .1);
tl.to(".f", { borderColor: "#c9e83c", backgroundColor: "rgba(201,232,60,.14)", duration: .2, stagger: B, yoyo: true, repeat: 1 }, 4 * B);
tl.to("#root > *:not(.grid)", { opacity: 0, duration: .2 }, DUR - .2);
""")

SCENES["apply"] = ("""
#a-l1 { top: 300px; font-size: 52px; }
#a-l2 { top: 370px; font-size: 84px; line-height: 1.12; }
#a-l2 span { display: inline-block; }
#a-card { position: absolute; left: 318px; top: 590px; width: 372px; padding: 26px 26px 22px;
  border-radius: 40px; background: #fff; box-shadow: 0 30px 80px rgba(0,0,0,.45); text-align: center; }
#a-qr { display: block; width: 320px; height: 320px; image-rendering: pixelated; }
#a-cap { margin-top: 12px; padding: 10px 0; border-radius: 18px; background: #c9e83c; color: #0b1a45; font-size: 40px; }
#a-scan { position: absolute; left: 26px; right: 26px; top: 26px; height: 8px; border-radius: 4px; background: #ff5c5c; box-shadow: 0 0 24px #ff5c5c; opacity: 0; }
#a-info { position: absolute; left: 130px; width: 760px; top: 1068px; display: flex; flex-direction: column; gap: 4px; }
.row { display: flex; align-items: center; gap: 20px; font-size: 32px; font-weight: 500; }
.tag { flex: none; width: 160px; padding: 5px 0; border-radius: 999px; background: #c9e83c; color: #0b1a45; text-align: center; font-size: 28px; font-weight: 800; }
.row b { font-weight: 800; }
#a-logo { position: absolute; left: 404px; top: 1300px; width: 200px; padding: 12px 0; border-radius: 26px; background: #fff; text-align: center; }
#a-logo img { width: 160px; display: block; margin: 0 auto; }
""", """
<div class="grid"></div>
<div id="a-l1" class="c">토익 오픽 공부,</div>
<div id="a-l2" class="c bhs"><span>이번엔 <span class="lime">제대로</span></span><br /><span>시작해보세요!</span></div>
<div id="a-card"><img id="a-qr" src="assets/qr.png" alt="신청 QR코드" /><div id="a-cap" class="bhs">QR로 신청 바로가기</div><div id="a-scan"></div></div>
<div id="a-info">
  <div class="row"><span class="tag">교육장소</span>이천시 청년창업지원센터</div>
  <div class="row"><span class="tag">운영사무국</span><b>070-4922-2298</b></div>
  <div class="row"><span class="tag">이천시청</span>청년아동과 <b>031-645-3687</b></div>
</div>
<div id="a-logo"><img src="assets/icheon-logo.png" alt="이천시" /></div>
""", """
tl.fromTo("#a-l1", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: .3, ease: "power3.out" }, 0.05);
tl.fromTo("#a-l2 > span", { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: .3, ease: "power4.out", stagger: B }, B);
tl.fromTo("#a-card", { opacity: 0, scale: .3, rotation: 8 }, { opacity: 1, scale: 1, rotation: 0, duration: .45, ease: "back.out(1.7)" }, 3 * B);
tl.fromTo("#a-scan", { opacity: 0, y: 0 }, { opacity: .9, y: 320, duration: .8, ease: "sine.inOut" }, 4 * B);
tl.to("#a-scan", { opacity: 0, duration: .15 }, 4 * B + .8);
tl.fromTo(".row", { opacity: 0, x: -80 }, { opacity: 1, x: 0, duration: .3, ease: "power3.out", stagger: B * .7 }, 5 * B);
tl.fromTo("#a-logo", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .4 }, 7 * B);
tl.to("#a-card", { scale: 1.05, duration: B, yoyo: true, repeat: 3, ease: "sine.inOut" }, 8 * B);
""")


def scene_html(sid, dur, css, body, js):
    return f"""<!doctype html>
<html lang="ko">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>{FONTS}{css}</style>
      <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">{body}</div>
      <script>
        const B = {BEAT:.5f}, DUR = {dur:.3f};
        const tl = gsap.timeline({{ paused: true }});{js}        window.__timelines["{sid}"] = tl;
      </script>
    </template>
  </body>
</html>
"""


def main():
    t = 0.0
    clips = []
    for i, (sid, beats) in enumerate(CUTS):
        dur = beats * BEAT if beats else TOTAL - t
        css, body, js = SCENES[sid]
        (ROOT / "compositions" / f"{sid}.html").write_text(scene_html(sid, dur, css, body, js))
        clips.append(
            f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html"\n'
            f'        data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="{i % 2}" data-width="1080" data-height="1920"></div>'
        )
        t += dur
    css, body, js = DECO
    (ROOT / "compositions" / "deco.html").write_text(scene_html("deco", TOTAL, css, body, js))
    clips.append(
        f'      <div id="deco" data-composition-id="deco" data-composition-src="compositions/deco.html"\n'
        f'        data-start="0" data-duration="{TOTAL}" data-track-index="3" data-width="1080" data-height="1920"></div>'
    )
    index = f"""<!doctype html>
<html lang="ko">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>2026 이천시 청년특강 TOEIC & OPIC</title>
    <script src="gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0a173d; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #0a173d; }}
    </style>
  </head>
  <body>
    <!-- Generated by build.py. Music: the 127 BPM original bed from the AI coding promo.
         QR code regenerated from the Google Form link (decodes to the exact URL). -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{chr(10).join(clips)}
      <audio id="soundtrack" src="assets/audio/mix.mp3" data-start="0" data-duration="{TOTAL - 0.1:.1f}" data-track-index="2"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    (ROOT / "index.html").write_text(index)
    print("built", [(c[0], c[1]) for c in CUTS], "total", TOTAL)


if __name__ == "__main__":
    main()
