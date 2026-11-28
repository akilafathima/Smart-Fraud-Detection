
class Transaction:
    def __init__(self, transaction_id, amount,
                 transaction_hour, location_change,
                 international):

        self.transaction_id = transaction_id
        self.amount = amount
        self.transaction_hour = transaction_hour
        self.location_change = location_change
        self.international = international

    def display_transaction(self):
        print("\nTransaction Details")
        print("--------------------")
        print("Transaction ID:", self.transaction_id)
        print("Amount:", self.amount)
        print("Transaction Hour:", self.transaction_hour)
        print("Location Change:", self.location_change)
        print("International:", self.international)
