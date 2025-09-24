from app.user import User

def test_user_init():
    test_user = User('Steve', best_score=100)
    assert test_user.name == 'Steve', 'User name not defined'
    assert test_user.best_score == 100, 'User score incorrect'

