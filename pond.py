from enum import Enum
import uuid


class FishTypes(Enum):
    BUBBLE_FISH = 1
    SHARK = 2
    TRIANGLE_FISH = 3
    SEAHORSE = 4
    PUFFLE_FISH = 5



class Fish:
    def __init__(self, type):
        self.id = uuid.uuid4() # no checking required!
        self.type = type
    
    def __str__(self):
        return f"{self.type.name} {self.id}"
    
    def __repr__(self):
        return self.__str__()
    
    def __eq__(self, other):
        return self.id == other.id # which, in this case, always returns False as UUIDs are unique. Unless we're going to support this project for the next 100 years, we're good.
    
    def get_as_json(self):
        return {
            "id": self.id,
            "type": self.type.name
        }
    
class Pond:
    def __init__(self, id = uuid.uuid4()):
        self.id = id
        self.fish = set()

    def add_fish(self, fish):
        self.fish.append(fish)

    def remove_fish(self, fish):
        self.fish.remove(fish)

    def __str__(self):
        return f"Pond {self.id} with {len(self.fish)} fish"
    
    def __repr__(self):
        return self.__str__()