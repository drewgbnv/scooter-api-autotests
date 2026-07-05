import requests

BASE_URL = "https://d367580f-5c69-400e-a292-299427c06800.serverhub.praktikum-services.ru"

def create_order(order_body):
    return requests.post(f"{BASE_URL}/api/v1/orders", json=order_body)

def get_order_by_track(track_id):
    return requests.get(f"{BASE_URL}/api/v1/orders/track", params={"t": track_id})