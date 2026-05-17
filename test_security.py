from security_utils import validate_password


def test_valid_password():
    assert validate_password("Super_User_2026") is True


def test_password_too_short():
    assert validate_password("User1") is False


def test_password_without_digits():
    assert validate_password("SuperUserPassword") is False


def test_password_contains_admin_word():
    assert validate_password("Admin12345") is False
    assert validate_password("root_admin_pass") is False