#!/usr/bin/env python3
"""
Build script untuk Vercel deployment
Pastikan semua requirements terpenuhi
"""

import sys
import subprocess
import os

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"📦 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Success")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed")
        print(e.stderr)
        return False

def main():
    """Main build process"""
    print("🚀 Spotify Downloader API - Build Process")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Install dependencies
    if not run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies"
    ):
        return False
    
    # Verify imports
    print("\n🔍 Verifying imports...")
    required_modules = [
        'fastapi',
        'uvicorn',
        'spotipy',
        'yt_dlp',
        'pydantic',
        'dotenv',
    ]
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} not found")
            return False
    
    print("\n" + "=" * 50)
    print("✅ All checks passed!")
    print("\nNext steps:")
    print("1. Set environment variables on Vercel:")
    print("   - SPOTIFY_CLIENT_ID")
    print("   - SPOTIFY_CLIENT_SECRET")
    print("2. Deploy to Vercel")
    print("3. Test your API endpoints")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
