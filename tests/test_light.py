import pytest

@pytest.mark.light
def test_turn_on_off(light, admin_user):
    assert not light.status
    light.turn_on(admin_user)
    assert light.status
    light.turn_off(admin_user)
    assert not light.status

@pytest.mark.light
@pytest.mark.parametrize('value', [0, 20, 40, 60, 80, 100])
def test_set_temp(light, admin_user, value):
    light.turn_on(admin_user)
    light.set_brightness(admin_user, value)
    assert light.brightness == value
    light.turn_off(admin_user)
    assert light.brightness == value

@pytest.mark.light
@pytest.mark.parametrize('value', [-10, -20, 150, 200])
def test_set_wrong_temp(light, admin_user, value):
    with pytest.raises(ValueError):
        light.turn_on(admin_user)
        light.set_brightness(admin_user, value)


