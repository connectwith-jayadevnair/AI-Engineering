minutes = int(input("Parking Time: "))
hours = minutes // 60
remaining = minutes % 60
billable = hours
if remaining > 0:
    billable = hours + 1
print("Parking Duration:", hours, "Hours", remaining, "Minutes")
print("Billable Hours:", billable)
print("Parking Fee:", billable * 20)