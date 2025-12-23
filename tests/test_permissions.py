import pytest

@pytest.mark.permissions
@pytest.mark.parametrize(
    "user_role, device_type, method_name, args",
    [
        ("admin", "light", "turn_on", ()),
        ("admin", "light", "turn_off", ()),
        ("admin", "light", "set_brightness", (70,)),
        ("admin", "thermostat", "turn_on", ()),
        ("admin", "thermostat", "set_target_temp", (21.0,)),
        ("admin", "camera", "turn_on", ()),
        ("admin", "clock", "turn_on", ()),
        ("user", "light", "set_brightness", (50,)),
        ("user", "thermostat", "turn_off", ()),
        ("guest", "light", "turn_on", ()),
        ("guest", "light", "turn_off", ())
    ]
)
def test_allowed_operations(
    user_role, device_type, method_name, args,
    admin_user, regular_user, guest_user,
    light, thermostat, camera, clock, smarthome
):
    user_map = {"admin": admin_user, "user": regular_user, "guest": guest_user}
    user = user_map[user_role]

    device_map = {
        "light": light,
        "thermostat": thermostat,
        "camera": camera,
        "clock": clock,
    }
    device = device_map[device_type]

    method = getattr(device, method_name)
    method(user, *args)

@pytest.mark.permissions
@pytest.mark.parametrize(
    "user_role, device_type, method_name, args",
    [
        ("user", "camera", "turn_on", ()),
        ("user", "clock", "turn_on", ()),
        ("guest", "light", "set_brightness", (60,)),
        ("guest", "thermostat", "turn_on", ()),
        ("guest", "camera", "turn_off", ()),
        ("guest", "clock", "turn_on", ()),
        ("user", "camera", "start_recording", ())
    ]
)
def test_forbidden_operations(
    user_role, device_type, method_name, args,
    admin_user, regular_user, guest_user,
    light, thermostat, camera, clock
):
    user_map = {"admin": admin_user, "user": regular_user, "guest": guest_user}
    user = user_map[user_role]

    device_map = {
        "light": light,
        "thermostat": thermostat,
        "camera": camera,
        "clock": clock,
    }
    device = device_map[device_type]

    method = getattr(device, method_name)

    with pytest.raises(PermissionError):
        method(user, *args)

@pytest.mark.permissions
def test_smarthome_permissions(admin_user, regular_user, guest_user, light, smarthome):
    smarthome.add_device(admin_user, light)
    smarthome.remove_device(admin_user, light)

    smarthome.add_device(regular_user, light)
    with pytest.raises(PermissionError):
        smarthome.remove_device(regular_user, light)

    with pytest.raises(PermissionError):
        smarthome.add_device(guest_user, light)