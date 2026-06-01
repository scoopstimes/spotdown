# Advanced Features (Optional)

Dokumentasi fitur-fitur advanced untuk production deployment.

## 1. Rate Limiting

Untuk melindungi API dari abuse:

```bash
pip install slowapi
```

Update `main.py`:

```python
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.get("/api/search")
@limiter.limit("30/minute")  # 30 requests per minute
async def search_track(request: Request, q: str = Query(...)):
    # ... rest of code
```

## 2. Caching

Untuk mengurangi beban API:

```bash
pip install redis
```

```python
from redis import Redis
from functools import wraps

redis_client = Redis(host='localhost', port=6379, db=0)

def cache_result(expire_time=3600):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            cache_key = f"{func.__name__}:{str(args)}:{str(kwargs)}"
            
            # Check cache
            cached = redis_client.get(cache_key)
            if cached:
                return json.loads(cached)
            
            # Get result
            result = await func(*args, **kwargs)
            
            # Store in cache
            redis_client.setex(
                cache_key,
                expire_time,
                json.dumps(result)
            )
            
            return result
        return wrapper
    return decorator

@app.get("/api/search")
@cache_result(expire_time=3600)
async def search_track(q: str = Query(...)):
    # ... rest of code
```

## 3. API Key Authentication

Untuk production API:

```python
from fastapi import Header, HTTPException

def verify_api_key(x_token: str = Header(...)):
    if x_token != os.getenv("API_KEY"):
        raise HTTPException(status_code=403, detail="Invalid API key")
    return x_token

@app.get("/api/search")
async def search_track(q: str = Query(...), api_key: str = Depends(verify_api_key)):
    # ... rest of code
```

Usage:
```bash
curl -H "X-Token: your-api-key" "http://localhost:8000/api/search?q=test"
```

## 4. Request/Response Logging

```python
import logging
from fastapi.middleware.trustedhost import TrustedHostMiddleware

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"{request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response: {response.status_code}")
    return response
```

## 5. Error Handling & Monitoring

```python
from sentry_sdk import init, capture_exception

init("your-sentry-dsn")

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}")
    capture_exception(exc)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error"}
    )
```

## 6. HTTPS & Security Headers

```python
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware

app.add_middleware(HTTPSRedirectMiddleware)

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response
```

## 7. Database Integration

Untuk menyimpan user searches:

```bash
pip install sqlalchemy
```

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./spotdowner.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Models
from sqlalchemy import Column, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Search(Base):
    __tablename__ = "searches"
    
    id = Column(Integer, primary_key=True)
    query = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# Use in endpoint
@app.get("/api/search")
async def search_track(q: str = Query(...), db = Depends(get_db)):
    # Log search
    search = Search(query=q)
    db.add(search)
    db.commit()
    
    # ... rest of code
```

## 8. Async Background Tasks

```python
from fastapi import BackgroundTasks

@app.get("/api/download")
async def download_track(url: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(notify_download_complete, url)
    return {"status": "download started"}

def notify_download_complete(url: str):
    # Send email, webhook, etc
    pass
```

## 9. WebSocket Support

Real-time search updates:

```python
from fastapi import WebSocket

@app.websocket("/ws/search")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        # Do search
        results = sp.search(q=data, type="track", limit=5)
        await websocket.send_json(results)
```

## 10. CI/CD Pipeline

`.github/workflows/deploy.yml`:

```yaml
name: Deploy to Vercel

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      - uses: vercel/action@master
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          prod: true
```

## Performance Tips

1. **Connection Pooling**
   ```python
   from spotipy.util import prompt_for_user_token
   # Reuse Spotify client
   ```

2. **Query Optimization**
   - Limit hasil search ke 10
   - Cache sering di-request data
   - Use pagination untuk hasil besar

3. **Async/Await**
   - Gunakan async untuk I/O operations
   - Hindari blocking calls

4. **Monitoring**
   - Setup Vercel Analytics
   - Monitor response time
   - Track error rates

## Deployment Checklist

- [ ] Environment variables set di Vercel
- [ ] CORS dikonfigurasi (jika perlu restrict)
- [ ] Rate limiting active
- [ ] Error handling implemented
- [ ] Logging setup
- [ ] Security headers added
- [ ] API documentation updated
- [ ] Tests passing
- [ ] Performance benchmarked

## Troubleshooting

### API Lambat
- Enable caching
- Add rate limiting
- Optimize database queries
- Consider CDN

### Timeout Errors
- Increase Vercel memory allocation
- Add request timeout
- Optimize Spotify API calls
- Cache results

### Authentication Issues
- Verify Spotify credentials
- Check token expiration
- Ensure proper scopes

---

Untuk pertanyaan lebih lanjut, lihat dokumentasi lengkap di README.md dan DEPLOY_GUIDE.md
