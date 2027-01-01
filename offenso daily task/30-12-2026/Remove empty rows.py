csv_rows = [(), ("id", "name"), (), ("1", "Alice"), ("2", "Bob"), ()]
clean = []
for row in csv_rows:
    if row:                   # an empty tuple counts as False
        clean.append(row)
print(clean)