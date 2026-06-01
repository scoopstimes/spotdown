"""
Vercel Serverless Handler
Compatible with Vercel Python Runtime
"""

import json
import os
import sys
from http.server import BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
import logging

# Setup logging
logger = logging.getLogger(__name__)

# Initialize Spotify when handler loads
try:
    from dotenv import load_dotenv
    load_dotenv()
    
    import spotipy
    from spotipy.oauth2 import SpotifyClientCredentials
    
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
except Exception as e:
    logger.error(f"Failed to initialize Spotify: {e}")
    sp = None


def parse_query_string(query_string):
    """Parse query string from URL"""
    if not query_string:
        return {}
    params = parse_qs(query_string)
    # Convert lists to single values
    return {k: v[0] if v else None for k, v in params.items()}


def json_response(data, status_code=200):
    """Return JSON response"""
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
            'Access-Control-Allow-Headers': 'Content-Type',
        },
        'body': json.dumps(data)
    }


def handler(request):
    """Main request handler"""
    
    # Parse request
    path = request.path
    query_string = request.query_string
    method = request.method
    
    params = parse_query_string(query_string)
    
    # CORS preflight
    if method == 'OPTIONS':
        return json_response({'status': 'ok'})
    
    try:
        # Root endpoint
        if path == '/' or path == '':
            return json_response({
                "message": "Welcome to Spotify Downloader API",
                "version": "1.0.0",
                "endpoints": {
                    "health": "/api/health",
                    "search": "/api/search?q=query",
                    "track": "/api/track/track_id",
                    "preview": "/api/preview/track_id",
                    "download": "/api/download?url=spotify_url"
                }
            })
        
        # Health check
        if path == '/api/health' or path == '/health':
            return json_response({"status": "healthy"})
        
        # Search endpoint
        if path == '/api/search':
            query = params.get('q')
            if not query:
                return json_response(
                    {"error": "Query parameter 'q' is required"},
                    status_code=400
                )
            
            if not sp:
                return json_response(
                    {"error": "Spotify client not configured"},
                    status_code=500
                )
            
            try:
                results = sp.search(q=query, type="track", limit=10)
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
                
                return json_response({
                    "success": True,
                    "query": query,
                    "results": tracks,
                    "total": len(tracks)
                })
            except Exception as e:
                logger.error(f"Search error: {e}")
                return json_response({"error": str(e)}, status_code=500)
        
        # Track info endpoint
        if path.startswith('/api/track/'):
            track_id = path.split('/api/track/')[1]
            
            if not sp:
                return json_response(
                    {"error": "Spotify client not configured"},
                    status_code=500
                )
            
            try:
                track = sp.track(track_id)
                return json_response({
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
                })
            except Exception as e:
                logger.error(f"Track error: {e}")
                return json_response({"error": str(e)}, status_code=500)
        
        # Preview endpoint
        if path.startswith('/api/preview/'):
            track_id = path.split('/api/preview/')[1]
            
            if not sp:
                return json_response(
                    {"error": "Spotify client not configured"},
                    status_code=500
                )
            
            try:
                track = sp.track(track_id)
                preview_url = track['preview_url']
                
                if not preview_url:
                    return json_response(
                        {"error": "Preview not available for this track"},
                        status_code=404
                    )
                
                return json_response({
                    "success": True,
                    "track_name": track['name'],
                    "artist": track['artists'][0]['name'] if track['artists'] else "Unknown",
                    "preview_url": preview_url
                })
            except Exception as e:
                logger.error(f"Preview error: {e}")
                return json_response({"error": str(e)}, status_code=500)
        
        # Download endpoint
        if path == '/api/download':
            url = params.get('url')
            if not url:
                return json_response(
                    {"error": "URL parameter is required"},
                    status_code=400
                )
            
            if not sp:
                return json_response(
                    {"error": "Spotify client not configured"},
                    status_code=500
                )
            
            try:
                # Extract track ID
                if "spotify.com/track/" in url:
                    track_id = url.split("spotify.com/track/")[1].split("?")[0]
                else:
                    track_id = url
                
                track = sp.track(track_id)
                track_name = track['name']
                artist_name = track['artists'][0]['name'] if track['artists'] else "Unknown"
                
                return json_response({
                    "success": True,
                    "track_name": track_name,
                    "artist": artist_name,
                    "track_id": track_id,
                    "preview_url": track['preview_url'],
                    "external_url": track['external_urls']['spotify'],
                    "image": track['album']['images'][0]['url'] if track['album']['images'] else None,
                    "duration_ms": track['duration_ms'],
                    "message": "Use preview_url to stream or integrate with your download service"
                })
            except Exception as e:
                logger.error(f"Download error: {e}")
                return json_response({"error": str(e)}, status_code=500)
        
        # Not found
        return json_response(
            {"error": "Endpoint not found"},
            status_code=404
        )
    
    except Exception as e:
        logger.error(f"Handler error: {e}")
        return json_response(
            {"error": "Internal server error", "message": str(e)},
            status_code=500
        )
