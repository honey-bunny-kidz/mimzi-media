#!/bin/bash
for f in "$@"; do
 d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out/$f.mp4)
 s=$(stat -c %s out/$f.mp4)
 echo "$f $(printf %.0f $d)s $((s/1000000))MB"
 ffmpeg -loglevel error -y -i out/$f.mp4 -vf "fps=8/$d,scale=480:-1,tile=4x2" -frames:v 1 -q:v 4 /tmp/cs_$f.jpg
done
