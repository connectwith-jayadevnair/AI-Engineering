metrics = [("10:00", 45), ("10:05", 62), ("10:10", 58)]
timestamps = []
cpu = []
for time, value in metrics:
    timestamps.append(time)
    cpu.append(value)
print("Timestamps:", timestamps)
print("CPU Usage:", cpu)