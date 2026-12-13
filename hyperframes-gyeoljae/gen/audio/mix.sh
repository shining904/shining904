#!/bin/bash
# Builds assets/mix.wav for the 결재 short (28 s). Times are on the final timeline.
# MAYOR: set to the mayor's "지금 바로." recording to drop it in at 18.55 s.
set -euo pipefail
cd "$(dirname "$0")"
MAYOR=${MAYOR:-}
LEN=28
inputs=(-i spyB.mp3 -i sfx/stamp3.wav -i sfx/whoosh.wav -i sfx/snap.wav -i "${DLG:-pw1.mp3}" -i sfx/latch.wav -i sfx/tick.wav -i sfx/stampBig.wav -i "${FIX:-fix1.mp3}" -i warm.mp3)
f="[0:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=eval=frame:volume='if(lt(t,10),0.85,if(lt(t,13.4),0.3,if(lt(t,14.4),0.6,if(lt(t,14.9),0.6-0.7*(t-14.4),0.25))))',atrim=0:19.6,afade=t=out:st=19.52:d=0.08[m];"
d(){ echo "[$1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=$2,adelay=$3|$3[$4];"; }
f+=$(d 1 1.0 4775 s1)$(d 2 0.35 5450 s2)$(d 3 0.8 8950 s3)$(d 4 1.7 10000 dl)$(d 5 0.9 13800 s5)$(d 6 0.7 14600 tk)$(d 7 1.0 19600 sb)$(d 8 1.7 ${FIXMS:-23050} lp)
f+="[9:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.9,afade=t=in:d=0.8,afade=t=out:st=1.9:d=1.2,adelay=24900|24900[wm];"
mix="[m][s1][s2][s3][dl][s5][tk][sb][lp][wm]"; n=10
if [ -n "$MAYOR" ]; then inputs+=(-i "$MAYOR"); f+="[10:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=1.8,adelay=18550|18550[my];"; mix+="[my]"; n=11; fi
f+="${mix}amix=inputs=$n:normalize=0,alimiter=limit=0.95,loudnorm=I=-15:TP=-1.5:LRA=11,apad,atrim=0:$LEN[out]"
ffmpeg -v error -y "${inputs[@]}" -filter_complex "$f" -map "[out]" -ar 48000 "${OUT:-../../assets/mix.wav}"
echo "mix.wav written"
