from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import yt_dlp
import os
import uuid
import glob

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create downloads directory if not exists
DOWNLOAD_DIR = "downloads"
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

# Mount downloads directory to serve files
app.mount("/downloads", StaticFiles(directory=DOWNLOAD_DIR), name="downloads")

class DownloadRequest(BaseModel):
    url: str

def cleanup_file(path: str):
    """Delete the file after some time or task completion if needed."""
    # For MVP, we might not delete immediately aka caching, or use a cron job.
    # But to prevent disk fill, maybe we should cleaning up old files?
    # For now, let's keep it simple.
    pass

@app.get("/")
def read_root():
    return {"message": "YouInsta Downloader Backend is running"}

@app.post("/api/download")
def download_video(item: DownloadRequest):
    try:
        video_id = str(uuid.uuid4())
        # Template for filename to avoid collisions and simplify serving
        out_tmpl = os.path.join(DOWNLOAD_DIR, f"{video_id}.%(ext)s")
        
        ydl_opts = {
            'outtmpl': out_tmpl,
            'format': '22/18/best[height<=720]/best',
            'noplaylist': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(item.url, download=True)
            filename = ydl.prepare_filename(info)
        
        # filename is the absolute/relative path. We need the basename to serve.
        basename = os.path.basename(filename)
        
        # Construct download URL (assuming running on localhost/emulator)
        # In production, this should be the public domain/IP.
        # For Android Emulator, use 10.0.2.2, but the device needs to hit the machine's IP.
        # This is tricky because the server doesn't know its external IP easily.
        # We'll return a relative path or handle it on client.
        # Or better, return the full path if we know the host. 
        # For now, let's return the relative path.
        download_url = f"/downloads/{basename}"
        
        return {
            "status": "success",
            "title": info.get('title', 'Video'),
            "download_url": download_url,
            "thumbnail": info.get('thumbnail')
        }
            
    except Exception as e:
        print(f"Error downloading: {e}")
        raise HTTPException(status_code=500, detail=str(e))
