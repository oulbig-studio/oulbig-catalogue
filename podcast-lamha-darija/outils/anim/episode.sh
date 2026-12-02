#!/bin/bash
# Étapes locales d'un épisode animé. usage: episode.sh <EPxx> <timeline.json> <voix.mp3> <dossier travail> <images A/B/C> [phase]
# phase prep : scènes + audio caméras + ouverture ; phase final : animation + assemblage (camA/B/C.mp4 présents)
set -e
EP=$1; TL=$2; VOIX=$3; W=$4; IMG=$5; PH=${6:-prep}; R=$(cd "$(dirname "$0")/../.." && pwd); A=$R/outils/anim; export NODE_PATH=$(npm root -g)
mkdir -p $W
if [ $PH = prep ]; then
  [ -f $W/scenes.json ] || python3 $A/scenes.py $TL $R/episodes/oral/$EP.json $W/scenes.json 0.3
  python3 $A/cams.py $W/scenes.json $VOIX $W
  node $A/overlay.js $W/scenes.json $W/ouverture
elif [ $PH = anim ]; then
  node $A/render.js $W/scenes.json $IMG $VOIX $W/anim.mp4 25
else
  [ -f $W/anim.mp4 ] || node $A/render.js $W/scenes.json $IMG $VOIX $W/anim.mp4 25
  python3 $A/compose.py $W/scenes.json $W/anim.mp4 $W $W/ouverture $VOIX $W/lamha-darija-${EP,,}-final.mp4
fi
