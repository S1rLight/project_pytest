import pytest

@pytest.mark.clock
def test_turn_on_off(clock, admin_user):
    clock.turn_on(admin_user)
    assert clock.status
    clock.turn_off(admin_user)
    assert not clock.status

@pytest.mark.clock
@pytest.mark.parametrize('func', ['set_12h', 'set_24h'])
def test_start_status_to_set(clock, admin_user, func):
    with pytest.raises(RuntimeError):
        method = getattr(clock, func)
        method(admin_user)

@pytest.mark.clock
@pytest.mark.parametrize('func', ['current_time', 'current_datetime'])
def test_start_status_to_datetime(clock, admin_user, func):
    with pytest.raises(RuntimeError):
       getattr(clock, func)

@pytest.mark.clock
def test_12h(clock, admin_user):
    clock.turn_on(admin_user)
    clock.set_12h(admin_user)
    hours = int(clock.current_time.split(':')[0])
    assert 0 <= hours <= 11

