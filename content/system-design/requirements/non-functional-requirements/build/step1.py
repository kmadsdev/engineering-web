# Step 1: the village's logbook. 100 calls of one year, and four ways to read them. Run: python3 step1.py
village = [5] * 26 + [6] * 30 + [7] * 22 + [8] * 12 + [9] * 2      # minutes from siren to arrival
night = [11, 11, 12, 12]                                           # too few volunteers at home
hill = [18, 19, 19, 20]                                            # the four calls to the house on the hill
calls = village + night + hill

def share(minutes, limit):
    return 100 * sum(m <= limit for m in minutes) / len(minutes)

if __name__ == "__main__":
    print(f"{len(calls)} calls, average {sum(calls) / len(calls):.1f} minutes")
    print(f"within 10 minutes: {share(calls, 10):.0f} of 100, target 90")
    print(f"within  5 minutes: {share(calls, 5):.0f} of 100, target 99")
    print(f"on the hill: {share(hill, 10):.0f} of 100, average {sum(hill) / len(hill):.0f} minutes")
