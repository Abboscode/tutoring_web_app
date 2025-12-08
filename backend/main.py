from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import FileResponse
from pathlib import Path
from utills import chunk_generator
from fastapi.middleware.cors import CORSMiddleware




app=FastAPI()
VIDEO_DIR=Path("videos")
# Allow all origins (for testing; restrict in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or list your frontend URLs
    allow_methods=["GET", "OPTIONS"],
    allow_headers=["*"],
)
@app.get("/")
async def read_root():
    return {"message": "World!"}


@app.get("/video/{video_id}/master.m3u8")
def serve_master_playlist(video_id: int):
    """
    Serve the master playlist for adaptive streaming.
    """
    file_path = VIDEO_DIR / str(video_id) / "master.m3u8"
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Master playlist not found")
    return FileResponse(file_path, media_type="application/vnd.apple.mpegurl")

# async def stream_video(video_id: int,range: str = Header(None)):
#     FILE_PATH=f"videos/{video_id}.mp4"
#     if not os.path.exists(FILE_PATH):
#         raise HTTPException(status_code=404, detail="Video not found")
    
#     file_size=os.path.getsize(FILE_PATH)
#     #Handle Range Header(e.g., bytes=0-)
#     start=0
#     end=file_size -1
    
#     if range:
#         try:
#             #parse range header "bytes=start-end"
#             bytes_range=range.replace("bytes=","").split("-")
#             start=int(bytes_range[0])
#             if bytes_range[1]:
#                 end=int(bytes_range[1])
#         except ValueError:
#             pass # If header is malformed, just return the whole file/default
        
#    # Ensure we don't go out of bounds
#     if start >= file_size:
#         start = 0
#         end = file_size - 1

#     # Calculate content length for this chunk
#     content_length = end - start + 1
        
#     headers = {
#         "Content-Range": f"bytes {start}-{end}/{file_size}",
#         "Accept-Ranges": "bytes",
#         "Content-Length": str(content_length),
#         "Content-Type": "video/mp4",
#     }
    
#     return StreamingResponse(
#         chunk_generator(FILE_PATH, start, end),
#         status_code=206, # 206 Partial Content is crucial for streaming
#         headers=headers,
#         media_type="video/mp4",
#     )


@app.get("/video/{video_id}/{resolution}/{filename}")
def serve_hls_files(video_id: int, resolution: str, filename: str):
    if resolution not in ["720p", "480p", "360p"]:
        raise HTTPException(status_code=400, detail="Invalid resolution")

    file_path = VIDEO_DIR / str(video_id) / resolution / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="File not found")

    media_type = (
        "application/vnd.apple.mpegurl" if filename.endswith(".m3u8") else "video/MP2T"
    )
    return FileResponse(file_path, media_type=media_type)