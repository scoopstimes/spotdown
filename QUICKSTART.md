# 📖 Quick Start Guide

Panduan cepat untuk mulai menggunakan Spotify Downloader API.

## ⚡ 5 Menit Setup

### Step 1: Get Spotify Credentials (1 min)

1. Buka https://developer.spotify.com/dashboard
2. Create App → Input name → Accept terms → Create
3. Copy **Client ID** dan **Client Secret**

### Step 2: Setup Lokal (2 menit)

```bash
# Clone/Extract project ke folder
cd spotdowner

# Create virtual env
python -m venv venv

# Activate
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env  # Windows
# atau: cp .env.example .env  # Mac/Linux

# Edit .env - masukkan Spotify credentials
SPOTIFY_CLIENT_ID=your_id_here
SPOTIFY_CLIENT_SECRET=your_secret_here
```

### Step 3: Run (1 menit)

```bash
python main.py
```

Buka: http://localhost:8000

### Step 4: Test (1 menit)

```bash
# Atau buka test.html di browser untuk interface yang bagus
curl "http://localhost:8000/api/search?q=Blinding%20Lights"
```

✅ Done! API sudah running lokal!

---

## 🚀 Deploy ke Vercel (10 menit)

### Option A: Push ke GitHub → Deploy Vercel

1. **Push ke GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/username/spotdowner.git
git push -u origin main
```

2. **Login ke Vercel**
   - Buka https://vercel.com
   - Click "New Project"
   - Import repository GitHub

3. **Add Environment Variables**
   - Go to Settings → Environment Variables
   - Add `SPOTIFY_CLIENT_ID`
   - Add `SPOTIFY_CLIENT_SECRET`

4. **Deploy**
   - Click Deploy!
   - Done! 🎉

### Option B: Docker (untuk testing)

```bash
# Setup
docker-compose up

# Buka: http://localhost:8000
```

---

## 📚 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Info & endpoints |
| `/health` | GET | Health check |
| `/api/search?q=query` | GET | Search tracks |
| `/api/track/{id}` | GET | Track info |
| `/api/preview/{id}` | GET | Preview URL |
| `/api/download?url=url` | GET | Download info |

---

## 💻 Usage Examples

### JavaScript
```javascript
const API = 'https://spotdowner-xxx.vercel.app';

// Search
fetch(`${API}/api/search?q=song_name`)
  .then(r => r.json())
  .then(data => console.log(data));

// Get info
fetch(`${API}/api/track/11dFghVXANMlKmJXsNCQvb`)
  .then(r => r.json())
  .then(data => console.log(data));
```

### Python
```python
import requests

API = 'https://spotdowner-xxx.vercel.app'

# Search
r = requests.get(f'{API}/api/search?q=song')
print(r.json())

# Get info
r = requests.get(f'{API}/api/track/11dFghVXANMlKmJXsNCQvb')
print(r.json())
```

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| Module not found | `pip install -r requirements.txt` |
| Spotify error | Check `.env` credentials |
| CORS error | Already enabled for all origins |
| Port already used | Change PORT in `.env` |
| Preview not available | Use external player or download |

---

## 📁 Project Structure

```
spotdowner/
├── main.py                  # Main API file
├── config.py               # Configuration
├── requirements.txt        # Dependencies
├── .env.example            # Template
├── .gitignore              # Git ignore
├── test.html               # Web test UI
├── Dockerfile              # Docker image
├── docker-compose.yml      # Docker compose
├── vercel.json             # Vercel config
├── README.md               # Full docs
├── DEPLOY_GUIDE.md         # Deploy guide
├── EXAMPLES.py             # Code examples
└── QUICKSTART.md           # This file
```

---

## 🎯 Next Steps

1. **Lokal Testing**
   - Test API dengan `test.html`
   - Try endpoints dengan curl/Postman

2. **Deploy**
   - Follow DEPLOY_GUIDE.md
   - Set environment variables
   - Deploy to Vercel

3. **Integration**
   - Use di web app Anda
   - Check EXAMPLES.py untuk code
   - Customize sesuai kebutuhan

4. **Production**
   - Add authentication
   - Setup monitoring
   - Add rate limiting
   - Custom domain

---

## 🆘 Need Help?

- **API Docs**: Buka http://localhost:8000/docs (FastAPI auto docs)
- **Examples**: Lihat `EXAMPLES.py`
- **Deploy Help**: Lihat `DEPLOY_GUIDE.md`
- **Issues**: Check console output

---

## 🎵 Enjoy! 

Your Spotify downloader API is ready to use! 🚀

**Pertanyaan?** Check README.md untuk dokumentasi lengkap.
