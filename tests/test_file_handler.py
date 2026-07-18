from utils import file_handler


def test_save_and_load_data(tmp_path, monkeypatch):
    """Test that data can be saved and loaded from JSON."""
    database_file = tmp_path / "database.json"

    monkeypatch.setattr(
        file_handler,
        "DATABASE_FILE",
        str(database_file)
    )

    data = {
        "users": [
            {
                "id": 1,
                "name": "Maurine",
                "email": "maurine@gmail.com",
                "projects": []
            }
        ]
    }

    file_handler.save_data(data)

    loaded_data = file_handler.load_data()

    assert loaded_data == data


def test_load_data_when_file_does_not_exist(tmp_path, monkeypatch):
    """Test that missing database files return an empty user list."""
    database_file = tmp_path / "missing.json"

    monkeypatch.setattr(
        file_handler,
        "DATABASE_FILE",
        str(database_file)
    )

    data = file_handler.load_data()

    assert data == {"users": []}


def test_load_data_with_invalid_json(tmp_path, monkeypatch):
    """Test that invalid JSON returns an empty user list."""
    database_file = tmp_path / "invalid.json"

    database_file.write_text(
        "This is not valid JSON",
        encoding="utf-8"
    )

    monkeypatch.setattr(
        file_handler,
        "DATABASE_FILE",
        str(database_file)
    )

    data = file_handler.load_data()

    assert data == {"users": []}