from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        order = {
            Light.RED: Light.GREEN,
            Light.GREEN: Light.AMBER,
            Light.AMBER: Light.RED
        }
        return order[self]

    @property
    def seconds(self):
        times = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }
        return times[self]


light = Light.RED

for i in range(4):
    print(light.name, light.seconds)
    light = light.next()