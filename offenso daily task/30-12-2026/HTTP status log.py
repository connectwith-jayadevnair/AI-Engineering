checks = [(200, "OK"), (404, "Not Found"), (500, "Server Error")]
for code, message in checks:
    print(f"[{code}] {message}")