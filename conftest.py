import pytest
import requests

import os
@pytest.fixture(scope="session",autouse=True)
def handers_Id():
    data=login_url_open()
    handers={
        "userId":str(data[0]),
        "sessionId":data[1]
    }
    yield handers




def login_url_open():
    url = os.getenv("url") + os.getenv("login_url")
    body = {
        "email":"1478997572@qq.com",
        "pwd": "eWLPHopE945d2ivttHaQTQ=="
    }
    r = requests.post(url, data=body).json()
    print(r)
    return r["result"]["userId"],r["result"]["sessionId"]




