import requests

class HttpMethods:
    headers = {'Content-Type': 'application/json'}
    cookie = ""

    @staticmethod
    def get(url, key, place_id):
        result = requests.get(url, headers=HttpMethods.headers, cookies=HttpMethods.cookie, params={'key':key, 'place_id': place_id})
        return result

    @staticmethod
    def post(url, body, params):
        result = requests.post(url, json=body, headers=HttpMethods.headers, cookies=HttpMethods.cookie, params={'key':params})
        return result

    @staticmethod
    def put(url, body, params):
        result = requests.put(url, json=body, headers=HttpMethods.headers, cookies=HttpMethods.cookie, params={'key':params})
        return result

    @staticmethod
    def delete(url, body):
        result = requests.delete(url, json=body, headers=HttpMethods.headers, cookies=HttpMethods.cookie)
        return result