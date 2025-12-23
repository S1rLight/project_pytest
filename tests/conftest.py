import pytest
from smarthouse import User, Role, Light, Thermostat, Camera, Clock, SmartHome

'-------------------------------------------------USERS-------------------------------------------------'

@pytest.fixture
def admin_user():
    return User("Админ", Role.ADMIN)


@pytest.fixture
def regular_user():
    return User("Пользователь", Role.USER)


@pytest.fixture
def guest_user():
    return User("Гость", Role.GUEST)

'-------------------------------------------------DEVICES-------------------------------------------------'

@pytest.fixture
def light():
    return Light("L1", "Лампа в гостиной")


@pytest.fixture
def thermostat():
    return Thermostat("T1", "Термостат в спальне")


@pytest.fixture
def camera():
    return Camera("CM1", "Камера у входа")


@pytest.fixture
def clock():
    return Clock("CL1", "Электронные часы")


@pytest.fixture
def smarthome(admin_user):
    sh = SmartHome()
    yield sh
    sh.clear(admin_user)

