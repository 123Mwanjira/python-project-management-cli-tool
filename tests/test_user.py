from models.user import User


def test_create_user():
    """Test that a user is created correctly."""
    user = User("Maurine", "maurine@gmail.com")

    assert user.name == "Maurine"
    assert user.email == "maurine@gmail.com"


def test_user_is_instance():
    """Test that the object created is a User."""
    user = User("John", "john@gmail.com")

    assert isinstance(user, User)