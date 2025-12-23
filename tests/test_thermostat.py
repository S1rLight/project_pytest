import pytest

@pytest.mark.thermostat
def test_turn_on_off(thermostat, admin_user):
    thermostat.turn_on(admin_user)
    assert thermostat.status
    thermostat.turn_off(admin_user)
    assert not thermostat.status

@pytest.mark.thermostat
@pytest.mark.parametrize('value', [5.4, 10, 15.8, 20, 30])
def test_set_target_current_temp(thermostat, admin_user, value):
    thermostat.turn_on(admin_user)

    thermostat.set_current_temp(admin_user, value)
    assert thermostat.current == value

    thermostat.set_target_temp(admin_user, value)
    assert thermostat.target == value

@pytest.mark.thermostat
@pytest.mark.parametrize('value', [-2.2, -30, 1, 4.9, 30.1, 50])
def test_set_wrong_target_current_temp(thermostat, admin_user, value):
    thermostat.turn_on(admin_user)

    with pytest.raises(ValueError):
        thermostat.set_current_temp(admin_user, value)
        thermostat.set_target_temp(admin_user, value)
