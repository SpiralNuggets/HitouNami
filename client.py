import socket
import struct
import threading
import time

MULTICAST_GROUP = "230.0.0.0"
MULTICAST_PORT = 12345 # bad port lmao
MULTICAST_TTL = 1

class MulticastClient:
    def __init__(self, group, port):
        self.group = group
        self.port = port
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
        self.sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, MULTICAST_TTL)

    def send(self, message):
        self.sock.sendto(message, (self.group, self.port))

class MulticastServer:
    def __init__(self, group, port):
        self.group = group
        self.port = port
        self.msg = None
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind(('', self.port))
        mreq = struct.pack("4sl", socket.inet_aton(self.group), socket.INADDR_ANY)
        self.sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
    
    def receive(self):
        while True:
            self.msg = self.sock.recv(10240)

class ServerThread(threading.Thread):
    def __init__(self, group, port):
        threading.Thread.__init__(self)
        self.multicast_server = MulticastServer(group, port)

    def run(self):
        self.multicast_server.receive()
    
    def get_message(self):
        return self.multicast_server.msg
    
    def close(self):
        self.multicast_server.sock.close()

if __name__ == "__main__":
    server_thread = ServerThread(MULTICAST_GROUP, MULTICAST_PORT)
    server_thread.start()
    client = MulticastClient(MULTICAST_GROUP, MULTICAST_PORT)
    testdict = {"id": "123", "type": "fish"}
    client.send(str(testdict).encode())
    time.sleep(1)
    print(server_thread.get_message())