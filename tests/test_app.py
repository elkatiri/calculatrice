
from app import app


def test_addition():
    client = app.test_client()
    r = client.get("/calcul?a=5&b=3&op=addition")
    assert r.json["resultat"] == 8


def test_soustraction():
    client = app.test_client()
    r = client.get("/calcul?a=5&b=3&op=soustraction")
    assert r.json["resultat"] == 2


def test_multiplication():
    client = app.test_client()
    r = client.get("/calcul?a=5&b=3&op=multiplication")
    assert r.json["resultat"] == 15


def test_division():
    client = app.test_client()
    r = client.get("/calcul?a=6&b=3&op=division")
    assert r.json["resultat"] == 2


def test_division_zero():
    client = app.test_client()
    r = client.get("/calcul?a=5&b=0&op=division")
    assert r.status_code == 400

