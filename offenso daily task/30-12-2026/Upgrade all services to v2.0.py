services = [("auth", "prod", "v1.4"), ("billing", "prod", "v1.2"), ("notify", "prod", "v1.0")]
updated = []
for name, env, version in services:
    updated.append((name, env, "v2.0"))   # tuples can't change, so make new ones
print(updated)