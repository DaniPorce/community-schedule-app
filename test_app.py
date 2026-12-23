from app import allowed_file, app


def test_allowed_file_accepts_only_xlsx():
    assert allowed_file("utenti.xlsx")
    assert not allowed_file("utenti.csv")
    assert not allowed_file("xlsx")


def test_index_route():
    app.config["TESTING"] = True
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
