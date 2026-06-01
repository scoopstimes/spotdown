# 🚀 Guide Deploy ke Vercel

Panduan lengkap untuk deploy Spotify Downloader API ke Vercel dan menggunakannya sebagai API di aplikasi web Anda.

## Prerequisites

Sebelum memulai, pastikan Anda memiliki:
- [GitHub Account](https://github.com) 
- [Vercel Account](https://vercel.com) (gratis)
- [Spotify Developer Account](https://developer.spotify.com)
- Git terinstall di komputer Anda

## Step 1: Persiapan Spotify API

### 1.1 Buat Spotify Developer Application

1. Buka [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
2. Login dengan akun Spotify Anda (atau daftar jika belum punya)
3. Klik "Create an App"
4. Isi nama aplikasi (contoh: "Spotify Downloader")
5. Setujui terms dan klik "Create"
6. Di halaman aplikasi, Anda akan melihat:
   - **Client ID**
   - **Client Secret** (klik "Show Client Secret")

### 1.2 Simpan Credentials

Simpan kedua nilai ini - kita akan butuh nanti:
```
Client ID: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
Client Secret: xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## Step 2: Setup Project Lokal

### 2.1 Setup Virtual Environment (Opsional tapi Recommended)

```bash
# Masuk ke folder project
cd spotdowner

# Buat virtual environment
python -m venv venv

# Activate virtual environment
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 2.2 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2.3 Setup Environment Variables

```bash
# Copy file contoh
cp .env.example .env
```

Edit `.env` dan masukkan Spotify credentials:
```
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
```

### 2.4 Test Lokal (Opsional)

```bash
python main.py
```

Buka browser dan kunjungi: `http://localhost:8000`

## Step 3: Push ke GitHub

### 3.1 Initialize Git Repository

```bash
# Masuk ke folder project
cd spotdowner

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Spotify Downloader API"
```

### 3.2 Create GitHub Repository

1. Buka [GitHub New Repository](https://github.com/new)
2. Nama repository: `spotdowner` (atau nama lain)
3. Deskripsi: "Spotify Downloader API"
4. Pilih "Public" atau "Private"
5. **Jangan** centang "Initialize this repository"
6. Klik "Create repository"

### 3.3 Push ke GitHub

```bash
# Add remote
git remote add origin https://github.com/YOUR_USERNAME/spotdowner.git

# Ganti branch name ke main jika perlu
git branch -M main

# Push
git push -u origin main
```

Sekarang repository Anda sudah ada di GitHub!

## Step 4: Deploy ke Vercel

### 4.1 Connect GitHub ke Vercel

1. Buka [Vercel Dashboard](https://vercel.com/dashboard)
2. Klik "New Project"
3. Klik "Import Git Repository"
4. Authorize Vercel untuk akses GitHub
5. Pilih repository `spotdowner`

### 4.2 Configure Project

1. **Framework Preset**: Python
2. **Root Directory**: `.` (biarkan default)
3. **Build Command**: 
   ```
   pip install -r requirements.txt
   ```
4. **Output Directory**: `.` (biarkan default)

### 4.3 Add Environment Variables

Di section "Environment Variables", tambahkan:

**Variable 1:**
- Name: `SPOTIFY_CLIENT_ID`
- Value: `[masukkan Client ID Anda]`

**Variable 2:**
- Name: `SPOTIFY_CLIENT_SECRET`
- Value: `[masukkan Client Secret Anda]`

Klik "Add" untuk kedua variable.

### 4.4 Deploy!

1. Klik "Deploy"
2. Tunggu proses deploy (biasanya 1-2 menit)
3. Setelah selesai, Anda akan mendapat URL seperti:
   ```
   https://spotdowner-xxx.vercel.app
   ```

**Selamat! API sudah live!** 🎉

## Step 5: Test API

### 5.1 Test Health Check

```bash
curl https://spotdowner-xxx.vercel.app/health
```

Response:
```json
{
  "status": "healthy"
}
```

### 5.2 Test Search

```bash
curl "https://spotdowner-xxx.vercel.app/api/search?q=Blinding%20Lights"
```

### 5.3 Test Track Info

```bash
curl "https://spotdowner-xxx.vercel.app/api/track/11dFghVXANMlKmJXsNCQvb"
```

## Step 6: Gunakan API di Web Anda

### Contoh: HTML + JavaScript

```html
<!DOCTYPE html>
<html>
<head>
    <title>Spotify Search</title>
</head>
<body>
    <h1>Search Spotify</h1>
    <input type="text" id="searchInput" placeholder="Search track...">
    <button onclick="search()">Search</button>
    <div id="results"></div>
    
    <script>
        const API_URL = 'https://spotdowner-xxx.vercel.app';
        
        async function search() {
            const query = document.getElementById('searchInput').value;
            const response = await fetch(`${API_URL}/api/search?q=${query}`);
            const data = await response.json();
            
            let html = '';
            data.results.forEach(track => {
                html += `
                    <div style="border: 1px solid #ddd; padding: 10px; margin: 10px 0;">
                        <img src="${track.image}" width="100">
                        <h3>${track.name}</h3>
                        <p>Artist: ${track.artist}</p>
                        <p>Album: ${track.album}</p>
                    </div>
                `;
            });
            
            document.getElementById('results').innerHTML = html;
        }
    </script>
</body>
</html>
```

### Contoh: React

```jsx
import { useState } from 'react';

export default function SpotifySearch() {
    const [query, setQuery] = useState('');
    const [results, setResults] = useState([]);
    const API_URL = 'https://spotdowner-xxx.vercel.app';
    
    const search = async () => {
        const response = await fetch(`${API_URL}/api/search?q=${query}`);
        const data = await response.json();
        setResults(data.results);
    };
    
    return (
        <div>
            <h1>Search Spotify</h1>
            <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Search track..."
            />
            <button onClick={search}>Search</button>
            
            <div>
                {results.map(track => (
                    <div key={track.id} style={{border: '1px solid #ddd', padding: '10px', margin: '10px 0'}}>
                        <img src={track.image} width="100" alt={track.name} />
                        <h3>{track.name}</h3>
                        <p>Artist: {track.artist}</p>
                        <p>Album: {track.album}</p>
                    </div>
                ))}
            </div>
        </div>
    );
}
```

### Contoh: Vue.js

```vue
<template>
    <div>
        <h1>Search Spotify</h1>
        <input
            v-model="query"
            placeholder="Search track..."
            @keyup.enter="search"
        />
        <button @click="search">Search</button>
        
        <div>
            <div v-for="track in results" :key="track.id" style="border: 1px solid #ddd; padding: 10px; margin: 10px 0;">
                <img :src="track.image" width="100" :alt="track.name" />
                <h3>{{ track.name }}</h3>
                <p>Artist: {{ track.artist }}</p>
                <p>Album: {{ track.album }}</p>
            </div>
        </div>
    </div>
</template>

<script>
export default {
    data() {
        return {
            query: '',
            results: []
        };
    },
    methods: {
        async search() {
            const API_URL = 'https://spotdowner-xxx.vercel.app';
            const response = await fetch(`${API_URL}/api/search?q=${this.query}`);
            const data = await response.json();
            this.results = data.results;
        }
    }
};
</script>
```

## Step 7: Update & Maintain

### Untuk Update Kode:

1. Buat perubahan lokal
2. Commit dan push ke GitHub:
```bash
git add .
git commit -m "Update: [describe changes]"
git push
```

3. Vercel akan otomatis deploy versi terbaru! ✨

### Update Environment Variables:

1. Buka [Vercel Dashboard](https://vercel.com/dashboard)
2. Pilih project `spotdowner`
3. Pergi ke Settings → Environment Variables
4. Edit variable yang ingin diubah
5. Klik "Redeploy" di tab "Deployments"

## Troubleshooting

### Error: "Spotify client not configured"
- Pastikan environment variables sudah di-set di Vercel
- Check di Settings → Environment Variables

### Error: "Module not found"
- Pastikan semua dependencies ada di `requirements.txt`
- Jalankan `pip freeze > requirements.txt` lokal, lalu push

### API Lambat/Timeout
- Spotify API rate limiting mungkin aktif
- Tambahkan caching ke API Anda
- Tingkatkan memory di Vercel

### CORS Error
- CORS sudah diaktifkan untuk semua origin (`allow_origins=["*"]`)
- Jika masih error, check browser console untuk detail

## Tips & Best Practices

1. **Keamanan:**
   - Jangan commit `.env` file
   - Jangan share Client Secret
   - Gunakan private repository untuk production

2. **Performance:**
   - Implementasikan caching
   - Gunakan rate limiting
   - Monitor API usage

3. **Reliability:**
   - Setup monitoring (Vercel punya built-in analytics)
   - Test API secara berkala
   - Setup error logging

## Contoh Real-World Integration

### Web Player dengan API Anda

```html
<!DOCTYPE html>
<html>
<head>
    <title>Spotify Mini Player</title>
    <style>
        body { font-family: Arial; max-width: 600px; margin: 50px auto; }
        .player { border: 1px solid #ddd; padding: 20px; border-radius: 10px; }
        input { width: 100%; padding: 10px; margin-bottom: 10px; }
        button { background: #1DB954; color: white; padding: 10px 20px; border: none; cursor: pointer; border-radius: 5px; }
        .track { margin-top: 20px; }
        .track img { width: 100%; border-radius: 10px; }
        audio { width: 100%; margin: 10px 0; }
    </style>
</head>
<body>
    <div class="player">
        <h1>🎵 Spotify Mini Player</h1>
        <input type="text" id="searchInput" placeholder="Search a track..." />
        <button onclick="search()">Search</button>
        
        <div id="results"></div>
    </div>
    
    <script>
        const API_URL = 'https://spotdowner-xxx.vercel.app';
        
        async function search() {
            const query = document.getElementById('searchInput').value;
            const response = await fetch(`${API_URL}/api/search?q=${query}`);
            const data = await response.json();
            
            let html = '<h2>Results:</h2>';
            data.results.forEach(track => {
                html += `
                    <div class="track" onclick="playTrack('${track.id}')">
                        <img src="${track.image}" alt="${track.name}" />
                        <h3>${track.name}</h3>
                        <p>${track.artist} - ${track.album}</p>
                        ${track.preview_url ? `<audio controls><source src="${track.preview_url}" type="audio/mpeg"></audio>` : '<p>No preview available</p>'}
                    </div>
                    <hr>
                `;
            });
            
            document.getElementById('results').innerHTML = html;
        }
        
        function playTrack(trackId) {
            alert('Track ID: ' + trackId + ' selected for playing!');
        }
    </script>
</body>
</html>
```

## Support & Resources

- [Spotify API Docs](https://developer.spotify.com/documentation/web-api)
- [Vercel Docs](https://vercel.com/docs)
- [FastAPI Docs](https://fastapi.tiangolo.com)
- [Python Spotipy Docs](https://spotipy.readthedocs.io)

---

**Selamat menggunakan Spotify Downloader API! 🚀🎵**
