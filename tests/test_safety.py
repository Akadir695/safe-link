from app.services.safety import (
    find_warnings,
    has_at_trick,
    is_very_long,
    uses_ip_address,
)


def test_ip_address_link_is_flagged():
    assert uses_ip_address("http://192.168.4.20/login")


def test_at_trick_is_flagged():
    assert has_at_trick("https://paypal.com@evil.com/login")


def test_at_sign_in_path_is_not_flagged():
    assert not has_at_trick("https://medium.com/@someone")


def test_very_long_link_is_flagged():
    assert is_very_long("https://evil.com/" + "a" * 300)


def test_normal_link_has_no_warnings():
    assert find_warnings("https://python.org") == []
