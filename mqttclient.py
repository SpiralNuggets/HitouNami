# so maybe we could use mqtt instead? i mean multicast groups are basically the same thing as mqtt topics

import paho.mqtt.client as mqtt

class MQTTClient:
    def __init__(self, broker, port, client_id):
        self.broker = broker
        self.port = port
        self.client_id = client_id
        self.client = mqtt.Client(client_id)
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.connect(broker, port, 60)
        self.client.loop_start()
    
    def on_connect(self, client, userdata, flags, rc):
        print("Connected with result code "+str(rc))
        self.client.subscribe("fish")
    
    def on_message(self, client, userdata, msg):
        print(msg.topic+" "+str(msg.payload))
        # no need for calling the server_thread.get_message() method, as the on_message method is called whenever a message is received
    
    def send(self, message):
        self.client.publish("fish", message)
    
    def close(self):
        self.client.loop_stop()
        self.client.disconnect()