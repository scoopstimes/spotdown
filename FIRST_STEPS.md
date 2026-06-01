# 🎯 First Steps - Mulai dari Sini!

Selamat datang! Panduan ini akan membimbing Anda mulai dari nol hingga API live di Vercel.

## 📋 Perkiraan Waktu
- **Setup Lokal**: 5-10 menit
- **Deploy ke Vercel**: 10-15 menit
- **Total**: ~30 menit

## 🔧 Prerequisites

Pastikan Anda sudah memiliki:
- ✅ Python 3.8+ terinstall ([Download](https://www.python.org))
- ✅ Git terinstall ([Download](https://git-scm.com))
- ✅ GitHub account ([Daftar gratis](https://github.com))
- ✅ Vercel account ([Daftar gratis](https://vercel.com))

Untuk test: Browser apapun (Chrome, Firefox, Safari, Edge)

## 🚀 Step 1: Get Spotify Credentials (2 menit)

### Langkah-Langkah:

1. **Buka**: https://developer.spotify.com/dashboard
   - Click "Log In" (atau sign up jika belum ada akun)
   - Login dengan Spotify account Anda (atau buat baru)

2. **Create Application**
   - Click "Create an App"
   - Isi "App name": `Spotify Downloader` (atau nama lain)
   - Centang "I agree to the Developer Terms..."
   - Click "Create"

3. **Copy Credentials**
   - Di halaman app, Anda akan lihat:
     - **Client ID** → Copy & simpan
     - **Client Secret** → Click "Show" → Copy & simpan
   
   Simpan kedua nilai ini (kita butuh nanti!)

## 💻 Step 2: Setup Lokal (5 menit)

### Terminal Commands (Windows, Mac, atau Linux)

```bash
# Step 1: Masuk ke project folder
cd spotdowner

# Step 2: Buat virtual environment
python -m venv venv

# Step 3: Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Step 4: Install dependencies
pip install -r requirements.txt

# Step 5: Copy environment template
# Windows:
copy .env.example .env
# Mac/Linux:
cp .env.example .env
```

### Edit .env file

Buka file `.env` dengan text editor (Notepad, VS Code, dll) dan isi:

```
SPOTIFY_CLIENT_ID=your_client_id_dari_spotify
SPOTIFY_CLIENT_SECRET=your_client_secret_dari_spotify
```

Ganti dengan nilai yang Anda copy dari Spotify!

## 🧪 Step 3: Test Lokal (3 menit)

### Jalankan Server

```bash
# Pastikan virtual environment sudah active
python main.py
```

Anda akan melihat output seperti:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Test API

Buka browser dan pergi ke:
```
http://localhost:8000
```

Atau test langsung interface:
```
http://localhost:8000/test.html
```

**Coba:**
1. Click "Search" tab
2. Search untuk "Blinding Lights"
3. Click "Search" button
4. Seharusnya Anda melihat results!

✅ Jika berhasil → Lanjut ke Step 4!

### Jalankan Automated Test (opsional)

```bash
python test_api.py
```

## 🐙 Step 4: Setup GitHub (5 menit)

### Create Repository

1. Buka https://github.com/new
2. **Repository name**: `spotdowner` (atau pilih nama sendiri)
3. **Description**: `Spotify Downloader API`
4. Pilih **Public** atau **Private**
5. **⚠️ JANGAN** centang "Initialize this repository"
6. Click **"Create repository"**

### Push Code

Jalankan commands ini di terminal (di folder spotdowner):

```bash
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Spotify Downloader API"

# Add remote (ganti YOUR_USERNAME dengan username GitHub Anda)
git remote add origin https://github.com/YOUR_USERNAME/spotdowner.git

# Rename branch to main (jika perlu)
git branch -M main

# Push
git push -u origin main
```

✅ Selesai! Code Anda sudah di GitHub!

## 🚀 Step 5: Deploy ke Vercel (10 menit)

### Connect & Deploy

1. **Login ke Vercel**
   - Buka https://vercel.com
   - Click "Sign Up" atau "Log In"
   - Pilih "GitHub" untuk authorization

2. **Create New Project**
   - Click "New Project"
   - Click "Import Git Repository"
   - Authorize Vercel untuk GitHub
   - Pilih repository `spotdowner` Anda

3. **Configure Project**
   - **Framework Preset**: Python
   - **Root Directory**: `.` (biarkan default)
   - **Build Command**: `pip install -r requirements.txt` (auto-filled)
   - Click "Environment Variables" section

4. **Add Environment Variables**
   - Click "Add New"
   - Name: `SPOTIFY_CLIENT_ID`
   - Value: [Paste Client ID dari Spotify]
   - Click "Add"
   
   - Click "Add New" lagi
   - Name: `SPOTIFY_CLIENT_SECRET`
   - Value: [Paste Client Secret dari Spotify]
   - Click "Add"

5. **Deploy!**
   - Click "Deploy" button
   - Tunggu 2-3 menit
   - Anda akan lihat "✅ Production Deployment Successful"

### Get Your URL

Di halaman Vercel, Anda akan lihat URL seperti:
```
https://spotdowner-xxx.vercel.app
```

**Ini adalah API Anda!** 🎉

## ✅ Verifikasi Deployment

### Test API di Vercel

Buka browser dan coba:
```
https://spotdowner-xxx.vercel.app/health
```

Seharusnya Anda lihat:
```json
{
  "status": "healthy"
}
```

### Test Search

```
https://spotdowner-xxx.vercel.app/api/search?q=Blinding%20Lights
```

## 🎵 Step 6: Gunakan API (di aplikasi Anda)

### JavaScript Example

```javascript
const API = 'https://spotdowner-xxx.vercel.app';

// Search
fetch(`${API}/api/search?q=Blinding%20Lights`)
  .then(r => r.json())
  .then(data => console.log(data));
```

### HTML Web App

Gunakan file `webapp.html` yang sudah saya sediakan:
1. Download file `webapp.html`
2. Edit line dengan API URL:
   ```javascript
   const API_URL = 'https://spotdowner-xxx.vercel.app';
   ```
3. Buka di browser
4. Done! 🎉

Lihat **EXAMPLES.py** untuk contoh di React, Vue, Python, dll!

## 📚 Dokumentasi Lanjutan

Sekarang Anda punya API working! Baca dokumentasi lebih lanjut:

- **README.md** - Referensi API lengkap
- **EXAMPLES.py** - Contoh integrasi berbagai bahasa
- **ADVANCED_FEATURES.md** - Setup production
- **DEPLOY_GUIDE.md** - Panduan deployment detail

## 🆘 Troubleshooting

### Problem: "Module not found"
```bash
# Pastikan virtual environment active, lalu:
pip install -r requirements.txt
```

### Problem: "SPOTIFY_CLIENT_ID not set"
- Check `.env` file ada
- Pastikan credentials benar
- Restart `python main.py`

### Problem: "Connection refused"
- Pastikan server running: `python main.py`
- Check PORT (default 8000) tidak bentrok

### Problem: API di Vercel return 500
- Check environment variables di Vercel dashboard
- Verifikasi Client ID & Secret benar
- Lihat "Logs" di Vercel project

## 🎯 Checklist

Jika semua ini done, Anda siap! ✅

- [ ] Python 3.8+ terinstall
- [ ] Spotify credentials didapat
- [ ] `.env` file dibuat dengan credentials
- [ ] `pip install -r requirements.txt` berhasil
- [ ] `python main.py` running lokal
- [ ] API di-test lokal (http://localhost:8000)
- [ ] Code di-push ke GitHub
- [ ] Deployed ke Vercel berhasil
- [ ] API live di-test (health check)
- [ ] API siap digunakan di aplikasi

## 🎉 Congratulations!

Anda sekarang punya:
✅ Working Spotify Downloader API
✅ Live di Vercel (dapat URL publik)
✅ Siap digunakan di aplikasi web

## 📞 Next Actions

1. **Explore API** - Test semua endpoints di `test.html` atau `webapp.html`
2. **Integrate** - Gunakan API di aplikasi Anda
3. **Share** - Share GitHub repository & Vercel URL
4. **Customize** - Tambahkan fitur sesuai kebutuhan

## 🔗 Useful Links

- [Spotify API Docs](https://developer.spotify.com/documentation/web-api)
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [Vercel Docs](https://vercel.com/docs)
- [Python Guide](https://docs.python.org/3/)

---

**Selamat! Anda sudah membuat API production-ready! 🚀🎵**

Jika ada pertanyaan, lihat README.md atau cek kode di main.py!

Terima kasih sudah menggunakan Spotify Downloader API! 💖
