from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(__file__))

from main import app

# Ensure CORS is enabled
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Export the FastAPI app for Vercel
handler = app
