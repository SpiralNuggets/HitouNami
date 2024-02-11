import json
import sys
from client import *
from pond import Fish, FishTypes


class Communicator:
    """Facilitates communication between multiple ponds."""
    def __init__(self,pond): # I'm sure we have to bond the pond with the communicator
        self.pond = pond
        self.server_thread = ServerThread(MULTICAST_GROUP, MULTICAST_PORT)
        self.server_thread.start()
        self.client = MulticastClient(MULTICAST_GROUP, MULTICAST_PORT)
        self.open_for_communication = True

    def send_fish(self, fish, pond_id):
        if fish not in self.pond.fish:
            return False # why would we send a fish that isn't in the pond?
        if self.open_for_communication == False:
            return False # we're not open for communication
        fish = fish.get_as_json()
        message = "move," + json.dumps(fish) + str(pond_id)
        while True:
            self.client.send(message.encode())
            message = self.server_thread.get_message()
            if message == "ack," + str(fish):
                self.pond.remove_fish(fish)
                return True # do whatever you want to do after the fish has been sent 
            if message == "rej," + str(fish):
                return False
            else:
                time.sleep(1)

    def receive_fish(self):
        while True:
            message = self.server_thread.get_message()
            if message.startswith("move,"):
                if self.open_for_communication == False:
                    self.client.send(("rej," + str(fish)).encode())
                    continue
                else:
                    fish = json.loads(message[5:])
                    self.pond.add_fish(Fish(FishTypes[fish["type"]], fish["id"]))
                    self.client.send(("ack," + str(fish)).encode())
            time.sleep(1)

    def hello_back(self, pond_id):
        self.client.send(("hello," + str(pond_id)).encode())

    def vote_shutdown(self):
        self.client.send("shutdown".encode())
        self.open_for_communication = False

    def poll(self): #literally pings to see if the ponds are  still alive
        pass