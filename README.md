# URL Shortener (Flask + SQLite)

## Run locally (VS Code terminal)
1. (Optional) create venv:
   python -m venv venv
   - Windows: venv\Scripts\activate
   - mac/linux: source venv/bin/activate
2. Install:
   pip install -r requirements.txt
3. Run:
   flask run --host=0.0.0.0 --port=5000
4. Open http://127.0.0.1:5000

## Run with Docker
docker-compose up --build

## Endpoints
- POST /shorten  (JSON { "url": "https://..." }) -> returns { short_url, short_code }
- GET /<code> -> redirects to original URL
- GET /admin -> simple listing of recent URLs
