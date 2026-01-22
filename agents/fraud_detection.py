# Objective -
# Detect fraudulent transactions in real-time.
# Decide automatically whether to BLOCK, OTP_VERIFICATION, or ALLOW.
# Explain the decision using Copilot.
# Use MCP for structured context + tool access.
# Orchestrate multi-agent reasoning via Flowise.
# Deploy on Azure for cloud scalability and persistence.

from core.message_queue import AzuraMessage
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest

class FraudDetectionAgent:
    def __init__(self):
        self.data = AzuraMessage.recive_messageData()

    def feature_engineering(self):
        self.data.drop_duplicated(inplace=True)


    def Fraud_detection(self):
        pass
