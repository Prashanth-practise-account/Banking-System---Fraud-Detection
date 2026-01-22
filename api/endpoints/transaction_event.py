import requests
import json
from azure.servicebus import ServiceBusMessage, ServiceBusClient


class AzuraMessage:
    def __init__(self):
        self.CONNECTION_STR = "AZURE_SERVICE_BUS_CONNECTION_STRING"
        self.QUEUE_NAME = "transaction"
        self.client = ServiceBusClient.from_connection_string(self.CONNECTION_STR)
        self.sender = self.client.get_queue_sender(queue_name=self.QUEUE_NAME)

    def fetch_transaction_via_get(self, params: dict):
        try:
            response = requests.get("http://127.0.0.1:8000/api/transactions/alert", params=params)
            response.raise_for_status()
            transaction_dict = response.json()
            print(f"✓ Transaction fetched via GET: {transaction_dict}")
            return transaction_dict
        except Exception as e:
            print(f"✗ Failed to fetch transaction: {e}")
            return None

    def send_messageData(self, transaction_dict: dict):
        try:
            message = ServiceBusMessage(json.dumps(transaction_dict))
            self.sender.send_messages(message)
            print(f"✓ Transaction sent to queue: {transaction_dict}")
        finally:
            self.sender.close()
            self.client.close()

    def receive_messageData(self):
        receiver = self.client.get_queue_receiver(queue_name=self.QUEUE_NAME, max_wait_time=5)
        print("Waiting for the Messages...")
        for msg in receiver:
            try:
                transaction_dict = json.loads(str(msg.body, "utf-8"))
                print(f"✓ Received transaction: {transaction_dict}")
                receiver.complete_message(msg)
            except Exception as e:
                print(f"✗ Failed to process message: {e}")
        receiver.close()
        self.client.close()
