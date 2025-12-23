import time
import pytest

@pytest.mark.camera
def test_turn_on_off(camera, admin_user):
    camera.turn_on(admin_user)
    assert camera.status
    camera.turn_off(admin_user)
    assert not camera.status

@pytest.mark.camera
@pytest.mark.parametrize('func', ['stop_recording1', 'start_recording'])
def test_wrong_status_to_recording(func, camera, admin_user):

    with pytest.raises((RuntimeError, AttributeError)):
        method = getattr(camera, func)
        method(admin_user)

@pytest.mark.camera
def test_start_stop_recording(camera, admin_user):
    camera.turn_on(admin_user)
    camera.start_recording(admin_user)
    time.sleep(3)
    camera.stop_recording(admin_user)
    assert camera.status
    assert camera.show_memory(admin_user)
    camera.remove(admin_user, 1)
    assert not camera.show_memory(admin_user)


@pytest.mark.camera
def test_start_to_start_recording(camera, admin_user):
    with pytest.raises(RuntimeError, match='Запись уже начата'):
        camera.turn_on(admin_user)
        camera.start_recording(admin_user)
        camera.start_recording(admin_user)

@pytest.mark.camera
def test_stop_to_stop_recording(camera, admin_user):
    with pytest.raises(RuntimeError, match='Запись не начата'):
        camera.turn_on(admin_user)
        camera.stop_recording(admin_user)
        camera.stop_recording(admin_user)


