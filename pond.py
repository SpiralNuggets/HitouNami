from enum import Enum
import random
import uuid
import pickle
import client
from log import get_logger
from PySide6.QtCore import QObject, Signal

log = get_logger(__name__)

class FishTypes(Enum):
    BUBBLE_FISH = 1
    SHARK = 2
    TRIANGLE_FISH = 3
    SEAHORSE = 4
    PUFFLE_FISH = 5

    @classmethod
    def get_enum_from_number(cls, number):
        for fish in cls:
            if fish.value == number:
                return fish
        return None



class Fish:
    def __init__(self, type, pond):
        self.id = uuid.uuid4() # no checking required!
        self.type = type
        self.genesis_pond = pond.get_id()

    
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
        self.fish = list()
        self.neighbor_ponds = list()
        client.MulticastClient(client.MULTICAST_GROUP, client.MULTICAST_PORT).send(("join," + str(self.id)).encode())

    def spawn_fish(self, type):
        fish = Fish(type, self)
        self.fish.append(fish)
        return fish

    def add_fish(self, fish):
        self.fish.append(fish)

    def spawn_fish(self, type):
        fish = Fish(FishTypes.get_enum_from_number(type), self)
        self.fish.append(fish)
        return fish

    def remove_fish(self, fish):
        self.fish.remove(fish)

    def __str__(self):
        return f"Pond {self.id} with {len(self.fish)} fish"
    
    def __repr__(self):
        return self.__str__()
    
    def get_id(self):
        return self.id
    
    def save_pond_state(self):
        pass

    def load_pond_state(self):
        pass

    def save_pond_to_file(self):
        with open(f"pond_{self.id}.pickle", "wb") as f:
            pickle.dump(self, f)

    def save_pond_to_file(self, filename):
        with open(filename, "wb") as f:
            pickle.dump(self, f)

    @classmethod
    def load_pond_from_file(cls, id):
        with open(f"pond_{id}.pickle", "rb") as f:
            return pickle.load(f)

    @classmethod
    def load_pond_from_file(cls, filename): # incase you give us a filename
        with open(filename, "rb") as f:
            return pickle.load(f)
        
    def fish_changed(self): #call this method whenever the fish list changes. will be used to update the GUI. maybe even the communicator?
        self.save_pond_to_file()
        log.debug(f"Fish changed in {self.id}")
        return Signal()

    def overload_pond(self):
        for i in range(random.randint(5, 10)*len(list(FishTypes))*100):
            self.spawn_fish(random.choice(list(FishTypes)))

    def vote_shutdown(self):
        pass

    def nuke_pond(self):
        self.fish.clear()
        self.fish_changed()
        

class Clock:
    def __init__(self):
        self.time = 0
    
    def tick(self):
        self.time += 1
        return self.time
    
    def get_time(self):
        return self.time