# Антон Талеев, 35-я когорта — Финальный проект. Инженер по тестированию плюс
import sender_stand_request_1
import data
 
# Тест. Создание заказа и получение его по треку
def test_create_order_and_get_by_track():
    create_response = sender_stand_request_1.create_order(data.order_body)
    track = sender_stand_request_1.get_track_from_response(create_response)
    get_response = sender_stand_request_1.get_order_by_track(track)
    assert get_response.status_code == 200