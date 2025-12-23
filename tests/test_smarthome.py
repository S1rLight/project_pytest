import pytest
from smarthouse import Light

@pytest.mark.smarthouse
@pytest.mark.parametrize('dev_1, dev_2, should_raise', [
    (Light('L1', 'Light_1'), Light('L1', 'Light_2'), True),
    (Light('L1', 'Light_1'), Light('L2', 'Light_2'), False)
])
def test_add_device(admin_user, smarthome, dev_1, dev_2, should_raise):
    if should_raise:
        with pytest.raises(KeyError):
            smarthome.add_device(admin_user, dev_1)
            smarthome.add_device(admin_user, dev_2)
    else:
        initial_memory = smarthome.show_all_devices(admin_user)
        smarthome.add_device(admin_user, dev_1)
        smarthome.add_device(admin_user, dev_2)
        memory = smarthome.show_all_devices(admin_user)
        assert len(initial_memory) != len(memory)

@pytest.mark.smarthouse
@pytest.mark.parametrize('dev_1, dev_2, should_raise', [
    (Light('L1', 'Light_1'), Light('L2', 'Light_2'), True),
    (Light('L1', 'Light_1'), Light('L2', 'Light_2'), False)
])
def test_remove_device(smarthome, admin_user, dev_1, dev_2, should_raise):
    if should_raise:
        smarthome.add_device(admin_user, dev_1)

        with pytest.raises(KeyError):
            smarthome.remove_device(admin_user, dev_2)

    else:
        smarthome.add_device(admin_user, dev_1)
        smarthome.add_device(admin_user, dev_2)
        memory_after_add = smarthome.show_all_devices(admin_user)

        smarthome.remove_device(admin_user, dev_1)
        smarthome.remove_device(admin_user, dev_2)
        memory_after_remove = smarthome.show_all_devices(admin_user)

        assert memory_after_add != memory_after_remove

@pytest.mark.smarthouse
def test_find_device(smarthome, admin_user):
    dev = Light('Id', 'Name')
    key = dev.id_name
    smarthome.add_device(admin_user, dev)
    obj = smarthome.find(admin_user, key)
    assert dev == obj


