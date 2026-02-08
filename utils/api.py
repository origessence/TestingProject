from gc import get_referents

from utils.http_methods import HttpMethods

base_url = "https://rahulshettyacademy.com"
key = "?key=qaclick123"
class GoogleMapsApi:

        @staticmethod
        def create_new_place():

            json_create_new_place = {
                "location": {
                    "lat": -38.383494,
                    "lng": 33.427362
                }, "accuracy": 50,
                "name": "Frontline house",
                "phone_number": "(+91) 983 893 3937",
                "address": "29, side layout, cohen 09",
                "types": [
                    "shoe park",
                    "shop"
                ],
                "website": "http://google.com",
                "language": "French-IN"
            }

            post_resource = "/maps/api/place/add/json"  # ресурс метода POST
            post_url = base_url + post_resource
            print(post_url)

            result_post = HttpMethods.post(post_url, json_create_new_place, "qaclick123")
            print(result_post.url)
            print(result_post.json())
            print(result_post.status_code)
            return result_post

        @staticmethod
        def get_new_place(place_id):
            get_resource = "/maps/api/place/get/json"
            get_url = base_url + get_resource
            print(get_url)

            result_get = HttpMethods.get(get_url, "qaclick123", place_id)
            print(result_get.url)
            print(result_get.json())
            print(result_get.status_code)
            return result_get

        @staticmethod
        def put_new_place(place_id):
            put_resource = "/maps/api/place/update/json"
            put_url = base_url + put_resource
            json_for_update = {
                "place_id": place_id,
                "address": "100 Lenina street, RU",
                "key": "qaclick123"
            }

            result_put = HttpMethods.put(put_url, json_for_update)
            print(result_put.json())
            print(result_put.status_code)
            return result_put

        @staticmethod
        def delete_new_place(place_id):

            delete_resource = "/maps/api/place/delete/json"  # ресурс метода Delete
            delete_url = base_url + delete_resource + key
            print(delete_url)
            json_for_delete = {
                "place_id": place_id
            }
            result_delete = HttpMethods.delete(delete_url, json_for_delete)
            print(result_delete.json())
            print(result_delete.status_code)
            return result_delete