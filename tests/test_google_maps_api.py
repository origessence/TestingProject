from requests import Response

from utils.api import GoogleMapsApi

class TestCreatePlace:

    def test_create_new_place(self):

        print("Метод POST")
        result_post = GoogleMapsApi.create_new_place()
        check_post = result_post.json()
        place_id = check_post.get("place_id")  # получения place_id для метода GET

        print("Метод GET")
        result_get = GoogleMapsApi.get_new_place(place_id)  # отправка метода Get

        print("Метод PUT")
        result_put = GoogleMapsApi.put_new_place(place_id)  # отправка метода Put