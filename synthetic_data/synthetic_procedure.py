import requests
import time
import random
from datetime import datetime, timedelta

API_URL = "http://localhost:8000/api/transactions/alert"


def generate_transaction_event():
    """Generate synthetic banking transaction event"""
    transaction_types = ["transfer", "withdrawal", "deposit", "payment", "wire"]
    statuses = ["completed", "pending", "failed"]
    risk_flags = ["low", "medium", "high", "critical"]
    accounts = [f"ACC{str(i).zfill(5)}" for i in range(1, 101)]  # 100 sample accounts

    amount = round(random.uniform(10, 100000), 2)

    return {
        "transaction_id": f"TXN{random.randint(100000, 999999)}",
        "customer_id":f"CXN{random.randint(100000, 999999)}",
        "timestamp": (datetime.utcnow() - timedelta(seconds=random.randint(0, 3600))).isoformat(),
        "transaction_type": random.choice(transaction_types),
        "status": random.choice(statuses),
        "amount": amount,
        "currency": "USD",
        "sender_account": random.choice(accounts),
        "receiver_account": random.choice(accounts),
        "risk_score": round(random.uniform(0, 1), 3),  # normalized risk score
        "risk_flag": random.choice(risk_flags),
        "metadata": {
            "location": random.choice(["New York", "London", "Mumbai", "Tokyo", "Berlin"]),
            "device": random.choice(["mobile_app", "web_portal", "atm"]),
            "ip_address": f"192.168.{random.randint(0, 255)}.{random.randint(0, 255)}"
        }
    }


class FraudDetection():
    pass


def send_transaction_event():
    """Send synthetic transaction event to API"""
    event = generate_transaction_event()
    try:
        response = requests.post(API_URL, json=event)
        print(
            f"✓ Event sent: {event['transaction_type']} of ${event['amount']} from {event['sender_account']} to {event['receiver_account']}")
        print(f"  Response: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"✗ Failed: {e}")


if __name__ == "__main__":
    print("Starting synthetic banking transaction event producer...")
    print("Press Ctrl+C to stop\n")

    try:
        while True:
            send_transaction_event()
            time.sleep(random.uniform(0.5, 2.0))  # Random interval
    except KeyboardInterrupt:
        print("\nStopped transaction event producer")
