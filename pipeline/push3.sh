#!/bin/bash
# push season-2 episodes ($@ = file stems) to mimzi-media
cd /home/claude/mimzi
R=/home/claude/mimzi-media
for f in "$@"; do
  cp out/$f.mp4 out/$f.srt $R/videos/; cp out/${f}_thumb.jpg $R/thumbnails/; cp episodes/$f.json $R/pipeline/episodes/
done
cp mzart.py mzlib.py mzlib2.py render.py tts.py thumbnail.py gen.py gen2.py batch.sh push3.sh sheetv.sh $R/pipeline/; cp episodes/schedule2.json $R/pipeline/episodes/
cd $R && git add -A && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -m "Mimzi season 2 (maths, phonics, logic): $*

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01SpcQDxdUSh5v9pDK714dKt" && git -c push.negotiate=true push -q origin main 2>&1 | tail -2; git log --oneline | head -1
