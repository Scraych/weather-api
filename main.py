import os
import requests
from datetime import datetime, timedelta
from fastapi import FastAPI, Query, HTTPException

app = FastAPI()

VERSION = os.getenv("VERSION", "0.1.0")
SERVICE = "weather"
AUTHOR = "alexander.shevela"
API_KEY = os.getenv("API_KEY", "")

@app.get("/info")
def get_info():
    return {
        "version": VERSION,
        "service": SERVICE,
        "author": AUTHOR
    }

@app.get("/info/weather")
def get_weather(
    city: str = Query(..., description="Город или координаты"),
    date_from: str = Query(None, description="Начальная дата YYYY-MM-DD"),
    date_to: str = Query(None, description="Конечная дата YYYY-MM-DD")
):
    today = datetime.now().date()
    yesterday = today - timedelta(days=1)

    # Если даты не переданы -> вчера и сегодня
    date_from = date_from or yesterday.isoformat()
    date_to = date_to or today.isoformat()

    url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}/{date_from}/{date_to}"
    params = {"key": API_KEY, "unitGroup": "metric", "contentType": "json"}

    resp = requests.get(url, params=params)
    if resp.status_code != 200:
        raise HTTPException(status_code=resp.status_code, detail=resp.text)
    return resp.json()

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)