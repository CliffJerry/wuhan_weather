import pytest 
import requests

Base_url = "http://api.open-meteo.com/v1/forecast"

def test_wuhan_weather_success():
    params = {
        "latitude": 30.464,
        "longitude": 114.415,
        "current": "temperature_2m",
        "daily": "temperature_2m_max,temperature_2m_min",
        "timezone": "Asia/Shanghai",
        "forecast_days": 3
    }
    resp = requests.get(Base_url, params=params,timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert "current" in data 
    assert -30 <= data["current"]["temperature_2m"] <= 50
    assert len(data["daily"]["time"]) == 3
    