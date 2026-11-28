
from transaction import Transaction
from fraud_detector import FraudDetector


def main():

    print("=" * 45)
    print("       SMART FRAUD DETECTION SYSTEM")
    print("=" * 45)

    detector = FraudDetector()
    detector.train_model()

    while True:

        print("\nEnter Transaction Details")

        transaction_id = input("Transaction ID: ")

        try:
            amount = float(input("Transaction Amount: "))
            hour = int(input("Transaction Hour (0-23): "))

            location_change = int(
                input("Location Changed? (1=Yes, 0=No): ")
            )

            international = int(
                input("International Transaction? (1=Yes, 0=No): ")
            )

            if amount < 0 or not 0 <= hour <= 23:
                print("Invalid amount or transaction hour!")
                continue

            if location_change not in [0, 1] or international not in [0, 1]:
                print("Please enter only 0 or 1!")
                continue

        except ValueError:
            print("Please enter valid numeric values!")
            continue

        transaction = Transaction(
            transaction_id,
            amount,
            hour,
            location_change,
            international
        )

        transaction.display_transaction()

        detector.predict_fraud(transaction)

        choice = input(
            "\nCheck another transaction? (yes/no): "
        )

        if choice.lower() != "yes":
            print("\nThank you for using Smart Fraud Detection System!")
            break


if __name__ == "__main__":
    main()
