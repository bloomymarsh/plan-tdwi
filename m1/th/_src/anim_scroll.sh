#!/bin/sh
# Infinite-scroll card (lesson/img/f_scroll_a.webp) from the ElevenLabs video anim_src/scroll.mp4
# (Seedance 2.5, start frame anim_src/scroll_start.jpg: the thumb swipes the feed from skateboarder to noodles to parrot).
cd "$(dirname "$0")" && ffmpeg -y -loglevel error -i anim_src/scroll.mp4 -vf "fps=12,scale=610:686:flags=lanczos" -c:v libwebp_anim -loop 0 -quality 72 -compression_level 4 ../lesson/img/f_scroll_a.webp
