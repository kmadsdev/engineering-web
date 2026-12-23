"""Step 1: which album survives which night? One photo a day, and today is Thursday."""
ALBUMS = {  # name: (the places it stands in, days between two deliveries)
    "living room": ({"living room", "Nora's house", "Riverside"}, 1),
    "bedroom":     ({"bedroom", "Nora's house", "Riverside"}, 1),
    "Emil":        ({"Emil's house", "Riverside"}, 1),
    "Lena":        ({"Lena's house", "Riverside"}, 1),
    "Grandma Ida": ({"Ida's house", "the mountains"}, 7),
}
SUNDAY, TODAY = 0, 4                    # a parcel leaves every Sunday
def photos(every):                      # 1,000 on Sunday evening, then one a day
    return 1000 + (TODAY - SUNDAY) // every * every

if __name__ == "__main__":
    for night, place in [("burst pipe", "living room"), ("fire", "Nora's house"), ("flood", "Riverside")]:
        left = {name: photos(every) for name, (places, every) in ALBUMS.items() if place not in places}
        lost = photos(1) - max(left.values())
        print(f"{night:10} {len(left)} albums left ({', '.join(left)}), photos lost: {lost}")
