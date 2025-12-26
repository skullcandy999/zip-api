# ZIP API

Simple API to create ZIP files from images.

## Endpoints

### GET /ping
Health check - returns "pong"

### POST /create-zip
Creates ZIP from base64 images or URLs.

```json
{
    "images": [
        {"filename": "image1.jpg", "data": "base64_string"},
        {"filename": "image2.jpg", "url": "https://..."}
    ]
}
```

### POST /create-zip-from-urls
Creates ZIP from image URLs only.

```json
{
    "urls": [
        {"url": "https://...", "filename": "image1.jpg"},
        {"url": "https://...", "filename": "image2.jpg"}
    ]
}
```

## Deploy to Render

1. Create new Web Service
2. Connect GitHub repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
