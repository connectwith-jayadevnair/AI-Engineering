events = [("charge", "TXN1"), ("refund", "TXN2"), ("charge", "TXN1"), ("charge", "TXN3")]
unique = []
for event in events:
    if event not in unique:
        unique.append(event)
print(unique)