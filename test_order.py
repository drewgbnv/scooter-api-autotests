# Андрей Губанов, 44-я когорта, Проект: Автоматизация API Самокат

import pytest
from api_requests import create_order, get_order_by_track

def test_create_and_get_order_by_track_success():
    order_data = {
        "firstName": "Петр",
        "lastName": "Петров",
        "address": "ул. Ленина, д. 10",
        "metroStation": 2,
        "phone": "+7 000 000 00 00",
        "rentTime": 3,
        "deliveryDate": "2026-08-15",
        "comment": "Оставить у двери",
        "color": ["BLACK"]
    }

    # 1. Запрос на создание заказа
    create_response = create_order(order_data)
    assert create_response.status_code == 201

    # 2. Сохранение трека заказа
    track_id = create_response.json().get("track")
    assert track_id is not None

    # 3. Запрос на получение заказа по треку
    get_response = get_order_by_track(track_id)

    # 4. Проверка кода ответа (должен быть 200)
    assert get_response.status_code == 200