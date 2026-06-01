# 🎵 Spotify Downloader API

Aplikasi Python untuk download lagu Spotify dengan API yang dapat digunakan di aplikasi web lain. Dilengkapi dengan search, track info, dan download functionality.

## ✨ Fitur

- 🔍 **Search Track**: Cari lagu di Spotify
- 📊 **Track Info**: Dapatkan informasi detail lagu
- ⬇️ **Download Track**: Download audio dari Spotify
- 🎧 **Preview URL**: Dapatkan URL preview lagu
- 🔌 **RESTful API**: Mudah diintegrasikan ke aplikasi lain
- 📱 **CORS Enabled**: Bisa diakses dari domain berbeda

## 🚀 Quick Start

### Local Development

1. **Clone/Setup Project**
```bash
cd spotdowner
```

2. **Buat Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# atau
venv\Scripts\activate  # Windows
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup Environment Variables**
```bash
cp .env.example .env
```

5. **Edit `.env` dan masukkan Spotify Credentials**
```
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
```

6. **Jalankan Server**
```bash
python main.py
```

Server akan berjalan di `http://localhost:8000`

### Dapatkan Spotify Credentials

1. Buka https://developer.spotify.com/dashboard
2. Login atau buat akun
3. Buat aplikasi baru
4. Dapatkan `Client ID` dan `Client Secret`
5. Masukkan ke `.env`

## 📚 API Documentation

### Base URL
```
http://localhost:8000
# atau setelah deploy ke Vercel:
https://your-vercel-domain.vercel.app
```

### Endpoints

#### 1. **Health Check**
```
GET /health
```
Response:
```json
{
  "status": "healthy"
}
```

#### 2. **Root/Info**
```
GET /
```
Response:
```json
{
  "message": "Welcome to Spotify Downloader API",
  "version": "1.0.0",
  "endpoints": { ... }
}
```

#### 3. **Search Track**
```
GET /api/search?q=Blinding%20Lights
```

Query Parameters:
- `q` (required): Nama lagu atau artis

Response:
```json
{
  "success": true,
  "query": "Blinding Lights",
  "results": [
    {
      "id": "11dFghVXANMlKmJXsNCQvb",
      "name": "Blinding Lights",
      "artist": "The Weeknd",
      "album": "After Hours",
      "preview_url": "https://...",
      "external_url": "https://open.spotify.com/track/...",
      "uri": "spotify:track:11dFghVXANMlKmJXsNCQvb",
      "image": "https://..."
    }
  ],
  "total": 1
}
```

#### 4. **Get Track Info**
```
GET /api/track/{track_id}
```

Path Parameters:
- `track_id`: ID lagu Spotify

Example: `/api/track/11dFghVXANMlKmJXsNCQvb`

Response:
```json
{
  "success": true,
  "id": "11dFghVXANMlKmJXsNCQvb",
  "name": "Blinding Lights",
  "artist": "The Weeknd",
  "album": "After Hours",
  "duration_ms": 200040,
  "preview_url": "https://...",
  "external_url": "https://open.spotify.com/track/...",
  "image": "https://...",
  "uri": "spotify:track:11dFghVXANMlKmJXsNCQvb"
}
```

#### 5. **Get Preview URL**
```
GET /api/preview/{track_id}
```

Example: `/api/preview/11dFghVXANMlKmJXsNCQvb`

Response:
```json
{
  "success": true,
  "track_name": "Blinding Lights",
  "artist": "The Weeknd",
  "preview_url": "https://p.scdn.co/mp3-preview/..."
}
```

#### 6. **Download Track**
```
GET /api/download?url=spotify_url
```

Query Parameters:
- `url`: URL Spotify atau Track ID

Examples:
- `/api/download?url=https://open.spotify.com/track/11dFghVXANMlKmJXsNCQvb`
- `/api/download?url=11dFghVXANMlKmJXsNCQvb`

Response:
```json
{
  "success": true,
  "track_name": "Blinding Lights",
  "artist": "The Weeknd",
  "download_url": "https://...",
  "duration": 200040,
  "image": "https://..."
}
```

## 💻 Usage Examples

### JavaScript/Fetch
```javascript
// Search lagu
async function searchTrack(query) {
  const response = await fetch(`https://your-api.vercel.app/api/search?q=${query}`);
  const data = await response.json();
  return data;
}

// Dapatkan track info
async function getTrackInfo(trackId) {
  const response = await fetch(`https://your-api.vercel.app/api/track/${trackId}`);
  const data = await response.json();
  return data;
}

// Download track
async function downloadTrack(trackUrl) {
  const response = await fetch(`https://your-api.vercel.app/api/download?url=${trackUrl}`);
  const data = await response.json();
  return data;
}

// Get preview
async function getPreview(trackId) {
  const response = await fetch(`https://your-api.vercel.app/api/preview/${trackId}`);
  const data = await response.json();
  return data;
}
```

### Python
```python
import requests

API_URL = "https://your-api.vercel.app"

# Search
response = requests.get(f"{API_URL}/api/search?q=Blinding%20Lights")
print(response.json())

# Track info
response = requests.get(f"{API_URL}/api/track/11dFghVXANMlKmJXsNCQvb")
print(response.json())

# Download
response = requests.get(f"{API_URL}/api/download?url=11dFghVXANMlKmJXsNCQvb")
print(response.json())

# Preview
response = requests.get(f"{API_URL}/api/preview/11dFghVXANMlKmJXsNCQvb")
print(response.json())
```

### cURL
```bash
# Search
curl "https://your-api.vercel.app/api/search?q=Blinding%20Lights"

# Track info
curl "https://your-api.vercel.app/api/track/11dFghVXANMlKmJXsNCQvb"

# Download
curl "https://your-api.vercel.app/api/download?url=11dFghVXANMlKmJXsNCQvb"

# Preview
curl "https://your-api.vercel.app/api/preview/11dFghVXANMlKmJXsNCQvb"
```

## 🚀 Deploy ke Vercel

### Prerequisites
- Akun Vercel (https://vercel.com)
- Spotify API Credentials

### Langkah Deploy

1. **Push ke GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/your-username/spotdowner.git
git push -u origin main
```

2. **Import ke Vercel**
- Buka https://vercel.com/new
- Import repository GitHub Anda
- Pilih Framework: Python
- Build Command: `pip install -r requirements.txt`

3. **Set Environment Variables**
- Di Vercel dashboard, pergi ke Settings → Environment Variables
- Tambahkan:
  - `SPOTIFY_CLIENT_ID`: your_client_id
  - `SPOTIFY_CLIENT_SECRET`: your_client_secret

4. **Deploy**
- Klik Deploy
- Tunggu proses selesai
- API siap digunakan!

## 🔒 Security Tips

1. **Jangan expose .env file**
   - Tambahkan `.env` ke `.gitignore`

2. **Protect API dengan Rate Limiting** (opsional)
   - Install: `pip install slowapi`
   - Setup rate limiting di main.py

3. **Gunakan API Key** (untuk production)
   - Tambahkan authentication layer

## 📋 Requirements

- Python 3.8+
- FastAPI
- Spotipy
- yt-dlp
- FFmpeg (untuk download audio)

## 🐛 Troubleshooting

### Error: "Spotify credentials not configured"
- Pastikan `.env` file ada di root directory
- Pastikan `SPOTIFY_CLIENT_ID` dan `SPOTIFY_CLIENT_SECRET` sudah diisi

### Error: "FFmpeg not found"
- Install FFmpeg:
  - Linux: `sudo apt-get install ffmpeg`
  - Mac: `brew install ffmpeg`
  - Windows: Download dari https://ffmpeg.org/download.html

### Error: "Preview not available for this track"
- Tidak semua track punya preview URL
- Gunakan endpoint `/api/download` sebagai alternatif

## 📝 License

MIT License - Feel free to use this project

## 👨‍💻 Author

Dibuat dengan ❤️ untuk music lovers

---

**Happy Downloading! 🎵**
