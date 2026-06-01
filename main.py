from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp
import os
from dotenv import load_dotenv
import io
from typing import Optional
import logging
import subprocess
import json
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()

app = FastAPI(
    title="Spotify Downloader API",
    description="Download Spotify tracks as audio files",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Spotify client
SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

if SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET:
    auth_manager = SpotifyClientCredentials(
        client_id=SPOTIFY_CLIENT_ID,
        client_secret=SPOTIFY_CLIENT_SECRET
    )
    sp = spotipy.Spotify(auth_manager=auth_manager)
else:
    sp = None
    logger.warning("Spotify credentials not configured")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Spotify Downloader API",
        "version": "1.0.0",
        "endpoints": {
            "track": "/api/track/{track_id}",
            "search": "/api/search?q=query",
            "download": "/api/download?url=spotify_url",
            "health": "/health"
        }
    }


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/api/search")
async def search_track(q: str = Query(..., min_length=1)):
    """
    Search for tracks on Spotify
    
    Example: /api/search?q=Blinding%20Lights
    """
    try:
        if not sp:
            raise HTTPException(status_code=500, detail="Spotify client not configured")
        
        results = sp.search(q=q, type="track", limit=10)
        
        tracks = []
        for item in results['tracks']['items']:
            tracks.append({
                "id": item['id'],
                "name": item['name'],
                "artist": item['artists'][0]['name'] if item['artists'] else "Unknown",
                "album": item['album']['name'],
                "preview_url": item['preview_url'],
                "external_url": item['external_urls']['spotify'],
                "uri": item['uri'],
                "image": item['album']['images'][0]['url'] if item['album']['images'] else None
            })
        
        return {
            "success": True,
            "query": q,
            "results": tracks,
            "total": len(tracks)
        }
    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/track/{track_id}")
async def get_track_info(track_id: str):
    """
    Get track information from Spotify
    
    Example: /api/track/11dFghVXANMlKmJXsNCQvb
    """
    try:
        if not sp:
            raise HTTPException(status_code=500, detail="Spotify client not configured")
        
        track = sp.track(track_id)
        
        return {
            "success": True,
            "id": track['id'],
            "name": track['name'],
            "artist": track['artists'][0]['name'] if track['artists'] else "Unknown",
            "album": track['album']['name'],
            "duration_ms": track['duration_ms'],
            "preview_url": track['preview_url'],
            "external_url": track['external_urls']['spotify'],
            "image": track['album']['images'][0]['url'] if track['album']['images'] else None,
            "uri": track['uri']
        }
    except Exception as e:
        logger.error(f"Track info error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/download")
async def download_track(url: str = Query(...)):
    """
    Get download options for track
    Supports multiple sources: preview, YouTube search, Spotify links
    
    Example: /api/download?url=https://open.spotify.com/track/11dFghVXANMlKmJXsNCQvb
    """
    try:
        # Extract track ID from Spotify URL
        if "spotify.com/track/" in url:
            track_id = url.split("spotify.com/track/")[1].split("?")[0]
        else:
            track_id = url
        
        if not sp:
            raise HTTPException(status_code=500, detail="Spotify client not configured")
        
        # Get track info
        track = sp.track(track_id)
        track_name = track['name']
        artist_name = track['artists'][0]['name'] if track['artists'] else "Unknown"
        preview_url = track['preview_url']
        
        download_options = {
            "success": True,
            "track": {
                "id": track['id'],
                "name": track_name,
                "artist": artist_name,
                "album": track['album']['name'],
                "image": track['album']['images'][0]['url'] if track['album']['images'] else None,
                "duration_ms": track['duration_ms'],
                "spotify_url": track['external_urls']['spotify']
            },
            "download_options": {
                "preview": {
                    "available": bool(preview_url),
                    "url": preview_url,
                    "duration": "30 seconds",
                    "quality": "128 kbps",
                    "format": "MP3",
                    "note": "Official Spotify preview"
                },
                "external_sources": [
                    {
                        "service": "YouTube Music",
                        "url": f"https://music.youtube.com/search?q={track_name} {artist_name}",
                        "note": "Search for official music"
                    },
                    {
                        "service": "Spotify Web Player",
                        "url": track['external_urls']['spotify'],
                        "note": "Play directly on Spotify"
                    },
                    {
                        "service": "Apple Music",
                        "url": f"https://music.apple.com/search?term={track_name} {artist_name}",
                        "note": "Search on Apple Music"
                    },
                    {
                        "service": "SoundCloud",
                        "url": f"https://soundcloud.com/search?q={track_name} {artist_name}",
                        "note": "Search on SoundCloud"
                    }
                ]
            },
            "recommendation": "For full track downloads, use Spotify Premium or official music services."
        }
        
        return download_options
        
    except Exception as e:
        logger.error(f"Download error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/preview/{track_id}")
async def get_preview(track_id: str):
    """
    Get preview URL for a track
    
    Example: /api/preview/11dFghVXANMlKmJXsNCQvb
    """
    try:
        if not sp:
            raise HTTPException(status_code=500, detail="Spotify client not configured")
        
        track = sp.track(track_id)
        preview_url = track['preview_url']
        
        if not preview_url:
            return {
                "success": False,
                "error": "Preview not available for this track"
            }
        
        return {
            "success": True,
            "track_name": track['name'],
            "artist": track['artists'][0]['name'] if track['artists'] else "Unknown",
            "preview_url": preview_url
        }
    except Exception as e:
        logger.error(f"Preview error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
