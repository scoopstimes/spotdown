#!/usr/bin/env python3
"""
Test script untuk Spotify Downloader API
Jalankan untuk verify setup Anda
"""

import sys
import os
import requests
import json
from datetime import datetime

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_header(text):
    print(f"\n{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}{text.center(60)}{Colors.END}")
    print(f"{Colors.BLUE}{'='*60}{Colors.END}\n")

def print_success(text):
    print(f"{Colors.GREEN}✅ {text}{Colors.END}")

def print_error(text):
    print(f"{Colors.RED}❌ {text}{Colors.END}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.END}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ️  {text}{Colors.END}")

def check_env_variables():
    """Check environment variables"""
    print_header("Step 1: Checking Environment Variables")
    
    client_id = os.getenv("SPOTIFY_CLIENT_ID")
    client_secret = os.getenv("SPOTIFY_CLIENT_SECRET")
    
    if not client_id:
        print_error("SPOTIFY_CLIENT_ID not set")
        return False
    else:
        print_success(f"SPOTIFY_CLIENT_ID: {client_id[:10]}...")
    
    if not client_secret:
        print_error("SPOTIFY_CLIENT_SECRET not set")
        return False
    else:
        print_success(f"SPOTIFY_CLIENT_SECRET: {client_secret[:10]}...")
    
    return True

def check_dependencies():
    """Check if dependencies are installed"""
    print_header("Step 2: Checking Dependencies")
    
    dependencies = [
        'fastapi',
        'uvicorn',
        'spotipy',
        'yt_dlp',
        'pydantic',
        'requests'
    ]
    
    all_installed = True
    for dep in dependencies:
        try:
            __import__(dep.replace('-', '_'))
            print_success(f"{dep}")
        except ImportError:
            print_error(f"{dep} - NOT INSTALLED")
            all_installed = False
    
    if not all_installed:
        print_warning("Install missing dependencies with: pip install -r requirements.txt")
    
    return all_installed

def test_api_endpoint(base_url, endpoint, description):
    """Test a single API endpoint"""
    try:
        response = requests.get(endpoint, timeout=5)
        if response.status_code == 200:
            print_success(f"{description} - {response.status_code}")
            return True
        else:
            print_error(f"{description} - Status: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error(f"{description} - Connection refused (API not running?)")
        return False
    except requests.exceptions.Timeout:
        print_error(f"{description} - Timeout")
        return False
    except Exception as e:
        print_error(f"{description} - {str(e)}")
        return False

def test_local_api():
    """Test local API"""
    print_header("Step 3: Testing Local API")
    
    base_url = "http://localhost:8000"
    
    endpoints = [
        (f"{base_url}/health", "Health Check"),
        (f"{base_url}/", "Root Endpoint"),
        (f"{base_url}/api/search?q=test", "Search Endpoint"),
    ]
    
    all_passed = True
    for endpoint, description in endpoints:
        if not test_api_endpoint(base_url, endpoint, description):
            all_passed = False
    
    return all_passed

def test_spotify_functionality():
    """Test Spotify functionality"""
    print_header("Step 4: Testing Spotify Functionality")
    
    base_url = "http://localhost:8000"
    
    # Test search
    try:
        response = requests.get(f"{base_url}/api/search?q=Blinding%20Lights", timeout=10)
        data = response.json()
        
        if data.get('success'):
            results = data.get('results', [])
            print_success(f"Search working - Found {len(results)} results")
            
            if results:
                track_id = results[0]['id']
                
                # Test track info
                response = requests.get(f"{base_url}/api/track/{track_id}", timeout=10)
                if response.status_code == 200:
                    print_success("Track Info working")
                else:
                    print_error("Track Info failed")
                
                # Test preview
                response = requests.get(f"{base_url}/api/preview/{track_id}", timeout=10)
                if response.status_code == 200:
                    print_success("Preview endpoint working")
                else:
                    print_error("Preview endpoint failed")
            
            return True
        else:
            print_error(f"Search failed: {data.get('error', 'Unknown error')}")
            return False
    except Exception as e:
        print_error(f"Spotify functionality test failed: {str(e)}")
        return False

def test_remote_api(url):
    """Test remote API on Vercel"""
    print_header(f"Step 5: Testing Remote API - {url}")
    
    endpoints = [
        (f"{url}/health", "Health Check"),
        (f"{url}/api/search?q=test", "Search Endpoint"),
    ]
    
    all_passed = True
    for endpoint, description in endpoints:
        try:
            response = requests.get(endpoint, timeout=10)
            if response.status_code == 200:
                print_success(f"{description} - {response.status_code}")
            else:
                print_error(f"{description} - Status: {response.status_code}")
                all_passed = False
        except Exception as e:
            print_error(f"{description} - {str(e)}")
            all_passed = False
    
    return all_passed

def main():
    """Main test runner"""
    print(f"{Colors.BLUE}")
    print("╔" + "═"*58 + "╗")
    print("║" + "Spotify Downloader API - Test Suite".center(58) + "║")
    print("╚" + "═"*58 + "╝")
    print(f"{Colors.END}")
    
    print_info("Testing Spotify Downloader API configuration...")
    
    all_passed = True
    
    # Check environment
    if not check_env_variables():
        print_warning("Skipping API tests - environment not configured")
        print_info("To setup: Copy .env.example to .env and fill in credentials")
    else:
        # Check dependencies
        if not check_dependencies():
            print_warning("Skipping API tests - dependencies not installed")
        else:
            # Test local API
            try:
                if not test_local_api():
                    print_warning("Local API tests failed")
                    print_info("Make sure to run: python main.py")
                else:
                    # Test Spotify functionality
                    if not test_spotify_functionality():
                        all_passed = False
            except Exception as e:
                print_warning(f"Local API tests error: {str(e)}")
    
    # Summary
    print_header("Test Summary")
    
    print_info("✅ = All tests on that step passed")
    print_info("❌ = One or more tests failed")
    print_info("⚠️  = Step was skipped due to prerequisites")
    
    print()
    print_info("Next steps:")
    print("  1. Local Testing: python main.py")
    print("  2. Deploy: Follow DEPLOY_GUIDE.md")
    print("  3. Test Remote: Update test URL with your Vercel domain")
    print()
    print_info("Documentation:")
    print("  - README.md - Full documentation")
    print("  - QUICKSTART.md - Quick start guide")
    print("  - DEPLOY_GUIDE.md - Deployment guide")
    print("  - EXAMPLES.py - Integration examples")
    print()

if __name__ == "__main__":
    try:
        from dotenv import load_dotenv
        load_dotenv()
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Test interrupted{Colors.END}")
        sys.exit(1)
    except Exception as e:
        print(f"\n{Colors.RED}Error: {str(e)}{Colors.END}")
        sys.exit(1)
