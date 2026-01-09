import valiRes
import requests

def test_valid():

    res = requests.get("https://jsonplaceholder.typicode.com/users/1")

    data = valiRes.valdChek(res)

    assert data['name'] == "Leanne Graham"

    assert data['email'] == "Sincere@april.biz"

    assert res.status_code == 200

    assert data['website'] == "hildegard.org"

    assert data['company']['name'] == "Romaguera-Crona"

