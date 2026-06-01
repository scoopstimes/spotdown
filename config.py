import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
    SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
    PORT = int(os.getenv("PORT", 8000))
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # API Settings
    API_TITLE = "Spotify Downloader API"
    API_VERSION = "1.0.0"
    API_DESCRIPTION = "Download Spotify tracks as audio files"
    
    # CORS Settings
    CORS_ORIGINS = ["*"]
    
    # YT-DLP Settings
    YDLP_QUIET = not DEBUG
    YDLP_NO_WARNINGS = True
    YDLP_SOCKET_TIMEOUT = 30
    
    # Limits
    MAX_SEARCH_RESULTS = 10
    DOWNLOAD_TIMEOUT = 60

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # Restrict CORS in production
    CORS_ORIGINS = [
        "https://yourdomain.com",  # Add your domains here
        "https://app.yourdomain.com",
    ]

def get_config():
    """Get appropriate config based on environment"""
    env = os.getenv("ENVIRONMENT", "development")
    if env == "production":
        return ProductionConfig()
    return DevelopmentConfig()
