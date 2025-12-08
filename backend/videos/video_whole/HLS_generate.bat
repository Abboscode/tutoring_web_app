@echo off
set INPUT=1.mp4
set OUTDIR=hls_output

REM Create folders
mkdir %OUTDIR%
mkdir %OUTDIR%\720p
mkdir %OUTDIR%\480p
mkdir %OUTDIR%\360p

echo Generating 720p...
ffmpeg -i %INPUT% -vf scale=1280:720 -c:v libx264 -crf 22 -preset fast -c:a aac -b:a 128k ^
 -f hls -hls_time 6 -hls_playlist_type vod ^
 -hls_segment_filename "%OUTDIR%/720p/720p_%%03d.ts" ^
 %OUTDIR%/720p/720p.m3u8

echo Generating 480p...
ffmpeg -i %INPUT% -vf scale=854:480 -c:v libx264 -crf 23 -preset fast -c:a aac -b:a 128k ^
 -f hls -hls_time 6 -hls_playlist_type vod ^
 -hls_segment_filename "%OUTDIR%/480p/480p_%%03d.ts" ^
 %OUTDIR%/480p/480p.m3u8

echo Generating 360p...
ffmpeg -i %INPUT% -vf scale=640:360 -c:v libx264 -crf 26 -preset fast -c:a aac -b:a 96k ^
 -f hls -hls_time 6 -hls_playlist_type vod ^
 -hls_segment_filename "%OUTDIR%/360p/360p_%%03d.ts" ^
 %OUTDIR%/360p/360p.m3u8

echo Creating master playlist...
(
echo #EXTM3U
echo #EXT-X-VERSION:3

echo #EXT-X-STREAM-INF:BANDWIDTH=2500000,RESOLUTION=1280x720
echo 720p/720p.m3u8

echo #EXT-X-STREAM-INF:BANDWIDTH=1200000,RESOLUTION=854x480
echo 480p/480p.m3u8

echo #EXT-X-STREAM-INF:BANDWIDTH=700000,RESOLUTION=640x360
echo 360p/360p.m3u8
) > %OUTDIR%/master.m3u8

echo Done!
pause
