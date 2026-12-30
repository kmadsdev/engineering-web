"""How old is a copy? The arithmetic of RFC 9111, section 4.2.3, and what a wrong clock does to it. Run: python3 age.py"""

def hms(t):
    return "%d:%02d:%02d" % (t // 3600, t // 60 % 60, t % 60)

def current_age(date, age, request_time, response_time, now, say=False):
    apparent_age = max(0, response_time - date)
    response_delay = response_time - request_time
    corrected_age_value = age + response_delay
    corrected_initial_age = max(apparent_age, corrected_age_value)
    resident_time = now - response_time
    if say:
        for name, how, value in (("apparent_age", "max(0, %s - %s)" % (hms(response_time), hms(date)), apparent_age),
                                 ("response_delay", "%s - %s" % (hms(response_time), hms(request_time)), response_delay),
                                 ("corrected_age_value", "%d + %d" % (age, response_delay), corrected_age_value),
                                 ("corrected_initial_age", "max(%d, %d)" % (apparent_age, corrected_age_value), corrected_initial_age),
                                 ("resident_time", "%s - %s" % (hms(now), hms(response_time)), resident_time),
                                 ("current_age", "%d + %d" % (corrected_initial_age, resident_time), corrected_initial_age + resident_time)):
            print("%-22s = %-28s = %2d s" % (name, how, value))
    return corrected_initial_age + resident_time

NOON = 12 * 3600
print("Samu's browser: Date 11:59:41, Age 29, asked 12:00:10, answered 12:00:12, now 12:00:30")
age = current_age(NOON - 19, 29, NOON + 10, NOON + 12, NOON + 30, say=True)
assert age == 49                                    # and 12:00:30 minus 11:59:41 is 49 s as well
print("max-age=60 leaves %d s\n" % (60 - age))

print("shop's clock   age on arrival   left of max-age=60")
for wrong in (-90, -30, 0, 90):                     # seconds that the shop's clock is ahead
    age = current_age(NOON + wrong, 0, NOON, NOON, NOON)
    print("%+5d s         %3d s            %3d s" % (wrong, age, max(0, 60 - age)))
