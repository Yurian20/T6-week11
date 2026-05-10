# Nama  : Yurian Fathur Fajar
# NIM   : F1D02310097
# Kelas : Pemrograman Visual D

import requests

BASE_URL = "https://api.pahrul.my.id/api/posts"


def get_posts():
    try:
        response = requests.get(BASE_URL, timeout=10)
        response.raise_for_status()

        data = response.json()

        # debug terminal
        print("GET POSTS SUCCESS")
        print(data)

        return data

    except requests.exceptions.RequestException as e:
        print("ERROR GET POSTS:", e)
        return []


def get_post(post_id):
    try:
        response = requests.get(f"{BASE_URL}/{post_id}", timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR GET POST:", e)
        return {}


def create_post(data):
    try:
        response = requests.post(BASE_URL, json=data, timeout=10)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR CREATE POST:", e)
        return {
            "success": False,
            "message": str(e)
        }


def update_post(post_id, data):
    try:
        response = requests.put(
            f"{BASE_URL}/{post_id}",
            json=data,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR UPDATE POST:", e)
        return {
            "success": False,
            "message": str(e)
        }


def delete_post(post_id):
    try:
        response = requests.delete(
            f"{BASE_URL}/{post_id}",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR DELETE POST:", e)
        return {
            "success": False,
            "message": str(e)
        }