amount = 50000
is_verified = False
is_suspicious = True
if amount > 10000 and (not is_verified or is_suspicious):
    print("Transaction Flagged")
else:
    print("Transaction Approved")