import json
import pytest

@pytest.mark.dh
def test_data_handling():
    with open("testData//creds.json") as data_file:
        creds = json.load(data_file)
        print(creds)

@pytest.mark.dh
def test_data_handling_with_jsonhandling():
    from utils.jsonhandling import jsonhandling
    creds = jsonhandling("testData//creds.json")
    print(creds)