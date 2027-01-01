logs = [("GET", "/home"), ("POST", "/login"), ("GET", "/home"), ("GET", "/items"), ("GET", "/home")]
counts = {}
for request in logs:
    counts[request] = counts.get(request, 0) + 1
print(counts)