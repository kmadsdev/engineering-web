# What a record costs, and how often it has to help. Run: python3 cost.py
WRITE, READERS, READ = 45, 8, 10                            # minutes, people, minutes
MEETING = 8 * 60                                            # eight people for an hour, in minutes
RECORDS = 36

if __name__ == "__main__":
    page = WRITE + READERS * READ
    assert page == 125
    print(f"one record              {page / 60:5.1f} hours of work")
    print(f"the same talk again     {MEETING / 60:5.1f} hours, three times {3 * MEETING / 60:.0f}")
    print(f"pays off if it saves a talk in {page / MEETING:.0%} of the cases, about 1 of {MEETING / page:.0f}")
    print(f"{RECORDS} records              {RECORDS * page / 60:5.0f} hours in five years, {RECORDS * page / 60 / 5:.0f} a year")
    print(f"reading all {RECORDS} again    {RECORDS * READ / 60:5.0f} hours for a new colleague")
