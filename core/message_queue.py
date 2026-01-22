from azure.servicebus import ServiceBusMessage,ServiceBusClient
from api.endpoints import transaction_event
import json

class AzuraMessage():
    def __init__(self):
        self.CONNECTION_STR = "AZURE_SERVICE_BUS_CONNECTION_STRING"
        self.QUEUE_NAME = "transaction"
        self.client = ServiceBusClient.from_connection_string(self.CONNECTION_STR)
        self.sender = self.client.get_queue_sender(queue_name=self.QUEUE_NAME)

    def send_messageData(self):
            message = ServiceBusMessage(json.dumps(transaction_event))
            self.sender.send_messages(message)
            print(f"Transaction sent: {transaction_event}")
            self.sender.close()
            self.client.close()

    def recive_messageData(self):
        reciver = self.client.get_queue_receiver(self.QUEUE_NAME,max_wait_time=5)
        print("Waiting for the Messages...")
        for msg in reciver:
            transaction_dict = json.loads(str(msg))
            print(f"Received transaction: {transaction_dict}")
            reciver.complete_message(msg)