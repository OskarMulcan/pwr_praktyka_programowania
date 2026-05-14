from typing import List

class Room:
    def __init__(self, name: str, wall_color: str):
        self.name = name
        self.wall_color = wall_color

class House:
    def __init__(self):
        self.numFloors = None
        self.rooms: List[Room] = []

class HouseBuilder:
    def __init__(self):
        self.house = House()

    def build(self):
        if self.house.numFloors is None:
            raise Exception("No numFloors defined")
        if len(self.house.rooms) == 0:
            raise Exception("No rooms defined")
        return self.house

    def setNumFloors(self, numFloors: int):
        self.house.numFloors = numFloors
        return self

    def addRoom(self, name: str, wall_color: str):
        self.house.rooms.append(Room(name=name, wall_color=wall_color))
        return self

house = HouseBuilder().setNumFloors(3).addRoom("Bedroom1", "white").addRoom("Bedroom2", "black").addRoom("Bathroom", "teal").addRoom("Kitchen", "yellow").build()
print(house.numFloors)
for room in house.rooms:
    print("Room:", room.name, end=" ")
    print("Wall color:", room.wall_color)
