import configuration
import requests
import data

def create_order(body): 
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH, json=body, headers=data.HEADERS)
    
def get_order_by_track(track): 
    params = {"t": track}
    return requests.get(configuration.URL_SERVICE + configuration.GET_ORDER_BY_TRACK_PATH, params=params)

def get_track_from_response(response):
    response.status_code == 200
    return response.json()["track"]