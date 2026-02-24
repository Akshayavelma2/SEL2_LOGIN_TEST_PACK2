import requests
from src.config.config import config

def build_headers(token=None):
    headers = {
        "Content-Type": "application/json"
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers

def get(endpoint, token=None):
    url = config.BASE_URL + endpoint
    return requests.get(url, headers=build_headers(token), timeout=config.TIMEOUT)

def post(endpoint, payload, token=None):
    url = config.BASE_URL + endpoint
    return requests.post(url, json=payload, headers=build_headers(token), timeout=config.TIMEOUT)

def put(endpoint, payload, token=None):
    url = config.BASE_URL + endpoint
    return requests.put(url, json=payload, headers=build_headers(token), timeout=config.TIMEOUT)

def delete(endpoint, token=None):
    url = config.BASE_URL + endpoint
    return requests.delete(url, headers=build_headers(token), timeout=config.TIMEOUT)