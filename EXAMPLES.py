"""
Integration examples for Spotify Downloader API
"""

# ============================================
# 1. Simple Requests (Python)
# ============================================

import requests

API_URL = "https://spotdowner-xxx.vercel.app"

def search_spotify(query):
    """Search tracks on Spotify"""
    response = requests.get(f"{API_URL}/api/search?q={query}")
    return response.json()

def get_track_info(track_id):
    """Get track information"""
    response = requests.get(f"{API_URL}/api/track/{track_id}")
    return response.json()

def get_preview(track_id):
    """Get preview URL"""
    response = requests.get(f"{API_URL}/api/preview/{track_id}")
    return response.json()

def download_track(track_url):
    """Get download info"""
    response = requests.get(f"{API_URL}/api/download?url={track_url}")
    return response.json()

# Usage
if __name__ == "__main__":
    # Search
    results = search_spotify("Blinding Lights")
    print("Search results:", results['results'][:1])
    
    # Get track info
    if results['results']:
        track_id = results['results'][0]['id']
        info = get_track_info(track_id)
        print("Track info:", info)
        
        # Get preview
        preview = get_preview(track_id)
        print("Preview:", preview)

# ============================================
# 2. Async Requests (Python + aiohttp)
# ============================================

import aiohttp
import asyncio

async def search_spotify_async(query):
    """Async search"""
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{API_URL}/api/search?q={query}") as resp:
            return await resp.json()

async def main():
    results = await search_spotify_async("Blinding Lights")
    print(results)

# asyncio.run(main())

# ============================================
# 3. Fetch API (JavaScript/Browser)
# ============================================

fetch_example = """
const API_URL = 'https://spotdowner-xxx.vercel.app';

// Search tracks
async function searchTracks(query) {
    const response = await fetch(`${API_URL}/api/search?q=${encodeURIComponent(query)}`);
    const data = await response.json();
    return data;
}

// Get track info
async function getTrackInfo(trackId) {
    const response = await fetch(`${API_URL}/api/track/${trackId}`);
    const data = await response.json();
    return data;
}

// Get preview
async function getPreview(trackId) {
    const response = await fetch(`${API_URL}/api/preview/${trackId}`);
    const data = await response.json();
    return data;
}

// Usage
searchTracks('Blinding Lights').then(results => {
    console.log(results);
});
"""

# ============================================
# 4. Axios (JavaScript/Node.js)
# ============================================

axios_example = """
const axios = require('axios');

const API_URL = 'https://spotdowner-xxx.vercel.app';

// Search
axios.get(`${API_URL}/api/search?q=Blinding Lights`)
    .then(response => console.log(response.data))
    .catch(error => console.error(error));

// Get info
axios.get(`${API_URL}/api/track/11dFghVXANMlKmJXsNCQvb`)
    .then(response => console.log(response.data))
    .catch(error => console.error(error));
"""

# ============================================
# 5. React Hook Example
# ============================================

react_hook_example = """
import { useState, useEffect } from 'react';

const useSpotifySearch = () => {
    const [results, setResults] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    
    const search = async (query) => {
        setLoading(true);
        setError(null);
        try {
            const response = await fetch(
                `https://spotdowner-xxx.vercel.app/api/search?q=${encodeURIComponent(query)}`
            );
            const data = await response.json();
            setResults(data.results || []);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };
    
    return { results, loading, error, search };
};

// Usage
function SpotifySearch() {
    const { results, loading, error, search } = useSpotifySearch();
    const [query, setQuery] = useState('');
    
    const handleSearch = (e) => {
        e.preventDefault();
        search(query);
    };
    
    return (
        <div>
            <form onSubmit={handleSearch}>
                <input
                    type="text"
                    value={query}
                    onChange={(e) => setQuery(e.target.value)}
                    placeholder="Search tracks..."
                />
                <button type="submit" disabled={loading}>
                    {loading ? 'Searching...' : 'Search'}
                </button>
            </form>
            
            {error && <p style={{color: 'red'}}>{error}</p>}
            
            <div>
                {results.map(track => (
                    <div key={track.id}>
                        <img src={track.image} width="100" alt={track.name} />
                        <h3>{track.name}</h3>
                        <p>{track.artist}</p>
                        <p>{track.album}</p>
                    </div>
                ))}
            </div>
        </div>
    );
}
"""

# ============================================
# 6. Vue 3 Composition API Example
# ============================================

vue_example = """
<template>
    <div>
        <form @submit.prevent="handleSearch">
            <input
                v-model="query"
                placeholder="Search tracks..."
                type="text"
            />
            <button type="submit" :disabled="loading">
                {{ loading ? 'Searching...' : 'Search' }}
            </button>
        </form>
        
        <div v-if="error" style="color: red;">{{ error }}</div>
        
        <div>
            <div v-for="track in results" :key="track.id">
                <img :src="track.image" width="100" :alt="track.name" />
                <h3>{{ track.name }}</h3>
                <p>{{ track.artist }}</p>
                <p>{{ track.album }}</p>
            </div>
        </div>
    </div>
</template>

<script setup>
import { ref } from 'vue';

const query = ref('');
const results = ref([]);
const loading = ref(false);
const error = ref(null);
const API_URL = 'https://spotdowner-xxx.vercel.app';

const handleSearch = async () => {
    loading.value = true;
    error.value = null;
    try {
        const response = await fetch(
            `${API_URL}/api/search?q=${encodeURIComponent(query.value)}`
        );
        const data = await response.json();
        results.value = data.results || [];
    } catch (err) {
        error.value = err.message;
    } finally {
        loading.value = false;
    }
};
</script>
"""

# ============================================
# 7. Express.js Backend Example
# ============================================

express_example = """
const express = require('express');
const fetch = require('node-fetch');

const app = express();
const API_URL = 'https://spotdowner-xxx.vercel.app';

// Search route
app.get('/api/search', async (req, res) => {
    try {
        const query = req.query.q;
        const response = await fetch(`${API_URL}/api/search?q=${query}`);
        const data = await response.json();
        res.json(data);
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

// Track info route
app.get('/api/track/:id', async (req, res) => {
    try {
        const response = await fetch(`${API_URL}/api/track/${req.params.id}`);
        const data = await response.json();
        res.json(data);
    } catch (error) {
        res.status(500).json({ error: error.message });
    }
});

app.listen(3000, () => {
    console.log('Server running on port 3000');
});
"""

# ============================================
# 8. cURL Examples
# ============================================

curl_examples = """
# Health check
curl https://spotdowner-xxx.vercel.app/health

# Search
curl "https://spotdowner-xxx.vercel.app/api/search?q=Blinding%20Lights"

# Track info
curl "https://spotdowner-xxx.vercel.app/api/track/11dFghVXANMlKmJXsNCQvb"

# Preview
curl "https://spotdowner-xxx.vercel.app/api/preview/11dFghVXANMlKmJXsNCQvb"

# Download
curl "https://spotdowner-xxx.vercel.app/api/download?url=11dFghVXANMlKmJXsNCQvb"
"""

# ============================================
# 9. GraphQL Query Example
# ============================================

graphql_example = """
query {
    searchTracks(query: "Blinding Lights") {
        id
        name
        artist
        album
        image
        preview_url
    }
}
"""

# ============================================
# 10. Postman Collection
# ============================================

postman_collection = """
{
    "info": {
        "name": "Spotify Downloader API",
        "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
    },
    "item": [
        {
            "name": "Health Check",
            "request": {
                "method": "GET",
                "url": "{{BASE_URL}}/health"
            }
        },
        {
            "name": "Search",
            "request": {
                "method": "GET",
                "url": "{{BASE_URL}}/api/search?q={{query}}"
            }
        },
        {
            "name": "Track Info",
            "request": {
                "method": "GET",
                "url": "{{BASE_URL}}/api/track/{{track_id}}"
            }
        },
        {
            "name": "Preview",
            "request": {
                "method": "GET",
                "url": "{{BASE_URL}}/api/preview/{{track_id}}"
            }
        }
    ],
    "variable": [
        {
            "key": "BASE_URL",
            "value": "https://spotdowner-xxx.vercel.app"
        }
    ]
}
"""

print("✅ Integration examples loaded")
print("📚 See examples above for your framework")
