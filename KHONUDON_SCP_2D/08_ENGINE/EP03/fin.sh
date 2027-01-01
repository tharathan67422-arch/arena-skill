cd $(dirname $0)
set -e
python3 go.py $(cat redo.txt) > go2.log 2>&1
python3 gor.py > gor.log 2>&1
for i in $(seq -w 0 31); do echo "file 'f_$i.mp4'"; done > out/list.txt
for i in $(seq -w 0 15); do echo "file 'r_$i.mp4'"; done > out/listr.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 24 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out/EP03_FULL_1080p.mp4 &
ffmpeg -y -loglevel error -f concat -safe 0 -i out/listr.txt -i reel.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest out/EP03_SHORT_9x16.mp4
wait
ffmpeg -y -loglevel error -i out/EP03_FULL_1080p.mp4 -vf scale=1280:720:flags=lanczos -c:v libx264 -preset veryfast -crf 24 -c:a copy -movflags +faststart out/EP03_FULL_720p.mp4
ls -la out/EP03*; grep -h RENDER_ go2.log gor.log
