import requests

from utils.urls import Urls
from utils.data import UserData


URLS = Urls.BASE_URL.rstrip('/')


def register_user(payload=None):
    if payload is None:
        payload = UserData.get_user_for_register()

    return requests.post(
        f'{URLS}/api/auth/register',
        json=payload
    )


def login_user(email, password):
    return requests.post(
        f'{URLS}/api/auth/login',
        json={
            'email': email,
            'password': password
        }
    )


def get_token(email, password):
    response = login_user(email, password)
    return response.json().get('accessToken')


def delete_user(access_token):
    headers = {
        'Authorization': access_token
    }
    return requests.delete(
        f'{URLS}/api/auth/user',
        headers=headers
    )