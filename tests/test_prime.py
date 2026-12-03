from src.prime import is_prime

def test_is_prime():
    assert is_prime(1) is False
    assert is_prime(16) is False
    assert is_prime(7) is True
