
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


class FraudDetector:

    def __init__(self):

        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            class_weight="balanced"
        )

        self.is_trained = False

    def train_model(self):

        data = {
            "amount": [
                500, 1000, 2000, 5000, 10000,
                50000, 90000, 70000, 300, 1500,
                80000, 60000, 400, 2500, 95000,
                200, 3000, 75000, 1200, 85000
            ],

            "hour": [
                10, 12, 14, 11, 15,
                2, 3, 1, 9, 13,
                2, 3, 10, 14, 1,
                11, 12, 2, 15, 3
            ],

            "location_change": [
                0, 0, 0, 0, 0,
                1, 1, 1, 0, 0,
                1, 1, 0, 0, 1,
                0, 0, 1, 0, 1
            ],

            "international": [
                0, 0, 0, 0, 0,
                1, 1, 1, 0, 0,
                1, 1, 0, 0, 1,
                0, 0, 1, 0, 1
            ],

            "fraud": [
                0, 0, 0, 0, 0,
                1, 1, 1, 0, 0,
                1, 1, 0, 0, 1,
                0, 0, 1, 0, 1
            ]
        }

        df = pd.DataFrame(data)

        X = df[
            ["amount", "hour",
             "location_change", "international"]
        ]

        y = df["fraud"]

        self.model.fit(X, y)

        self.is_trained = True

        print("\nMachine Learning Model Trained Successfully!")


    def predict_fraud(self, transaction):

        if not self.is_trained:
            print("Please train the model first!")
            return

        new_data = pd.DataFrame([{
            "amount": transaction.amount,
            "hour": transaction.transaction_hour,
            "location_change": transaction.location_change,
            "international": transaction.international
        }])

        prediction = self.model.predict(new_data)[0]

        probability = self.model.predict_proba(new_data)[0][1]

        print("\nFraud Detection Result")
        print("----------------------")

        if prediction == 1:

            print("WARNING! Suspicious Transaction Detected!")
            print("Status: FRAUD")

        else:

            print("Transaction Verified Successfully!")
            print("Status: LEGITIMATE")

        print("Fraud Probability: {:.2f}%".format(
            probability * 100
        ))
