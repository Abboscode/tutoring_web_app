from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.responses import StreamingResponse
import os
from utills import chunk_generator




app=FastAPI()


@app.get("/")
async def read_root():
    return {"message": "World!"}

@app.get("/videos/{video_id}")
async def stream_video(video_id: int,range: str = Header(None)):
    FILE_PATH=f"videos/{video_id}.mp4"
    if not os.path.exists(FILE_PATH):
        raise HTTPException(status_code=404, detail="Video not found")
    
    file_size=os.path.getsize(FILE_PATH)
    #Handle Range Header(e.g., bytes=0-)
    start=0
    end=file_size -1
    
    if range:
        try:
            #parse range header "bytes=start-end"
            bytes_range=range.replace("bytes=","").split("-")
            start=int(bytes_range[0])
            if bytes_range[1]:
                end=int(bytes_range[1])
        except ValueError:
            pass # If header is malformed, just return the whole file/default
        
   # Ensure we don't go out of bounds
    if start >= file_size:
        start = 0
        end = file_size - 1

    # Calculate content length for this chunk
    content_length = end - start + 1
        
    headers = {
        "Content-Range": f"bytes {start}-{end}/{file_size}",
        "Accept-Ranges": "bytes",
        "Content-Length": str(content_length),
        "Content-Type": "video/mp4",
    }
    
    return StreamingResponse(
        chunk_generator(FILE_PATH, start, end),
        status_code=206, # 206 Partial Content is crucial for streaming
        headers=headers,
        media_type="video/mp4",
    )