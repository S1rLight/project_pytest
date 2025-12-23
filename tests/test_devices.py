import pytest
from smarthouse import Light, Thermostat, Camera, Clock, Device

devices = [Light, Thermostat, Camera, Clock]

@pytest.mark.device
@pytest.mark.parametrize('id_name, name, should_raise', [
    (None, 'Name', True),
    ('Id', None, True),
    (None, None, True),
    (1, 'Name', True),
    ('Id', 1, True),
    ('Id', 'Name', False)

])
@pytest.mark.parametrize('Device_Class', devices)
def test_device_name_id(Device_Class, id_name, name, should_raise):
    if not issubclass(Device_Class, Device):
        raise RuntimeError(f"{Device_Class} не наследован от {Device}")

    if should_raise:
        with pytest.raises((ValueError, TypeError)):
            Device_Class(id_name, name)
    else:
        dev = Device_Class(id_name, name)
        assert dev.name == name
        assert dev.id_name == id_name




