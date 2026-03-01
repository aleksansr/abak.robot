import pytest


VALID_USER = "standard_user"
VALID_PASS = "secret_sauce"
WRONG_PASS = "wrong_password"
LOCKED_USER = "locked_out_user"


def test_valid_login(login_page):
    """Valid credentials redirect to the inventory page."""
    login_page.open()
    login_page.login(VALID_USER, VALID_PASS)
    assert "/inventory" in login_page.driver.current_url


def test_invalid_password(login_page):
    """Wrong password shows an error message."""
    login_page.open()
    login_page.login(VALID_USER, WRONG_PASS)
    error = login_page.get_error_message()
    assert "Epic sadface" in error


def test_locked_out_user(login_page):
    """Locked user account shows the locked-out error message."""
    login_page.open()
    login_page.login(LOCKED_USER, VALID_PASS)
    error = login_page.get_error_message()
    assert "locked out" in error.lower()
