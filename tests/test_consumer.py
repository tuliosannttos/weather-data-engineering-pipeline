import json


def test_json():

    message = json.dumps(

        {

            "city": "Belo Horizonte",

            "temperature": 25

        }

    )

    data = json.loads(message)

    assert data["city"] == "Belo Horizonte"

    assert data["temperature"] == 25