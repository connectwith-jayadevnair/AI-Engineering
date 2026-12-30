experience = float(input("Experience: "))
score = int(input("Technical Score: "))
if (experience >= 2 and score >= 70) or (experience >= 1 and score >= 90):
    print("Candidate Status: Shortlisted")
else:
    print("Candidate Status: Not Shortlisted")