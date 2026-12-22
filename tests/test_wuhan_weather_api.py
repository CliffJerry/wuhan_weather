import pytest 
import requests

Base_url = "http://api.open-meteo.com/v1/forecast"

@pytest.mark.parametrize(
    "city, lat, lon, expected_staus",
    [
        ("wuhan_jinronggang", 30.464, 114.415, 200),
        ("shenzhen_nanshan", 22.533, 113.930, 200),
        ("invails_coord", 999, 999, 400)
    ]
)

def test_wuhan_weather_success(city, lat, lon, expected_staus):
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m",
        "daily": "temperature_2m_max,temperature_2m_min",
        "timezone": "Asia/Shanghai",
        "forecast_days": 3
    }
    resp = requests.get(Base_url, params=params,timeout=10)
    assert resp.status_code == expected_staus
    
    if expected_staus == 200:
        assert "temperature_2m" in resp.json()["current"]
    else:
        assert resp.json().get("error") is True
        
    # data = resp.json()
    # assert -30 <= data["current"]["temperature_2m"] <= 50
    # assert len(data["daily"]["time"]) == 3
    