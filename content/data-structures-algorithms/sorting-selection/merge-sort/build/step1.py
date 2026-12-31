"""Step 1: two sorted piles become one. A photo is (day, what is on it)."""
looks = 0

def may_go_first(left, right):
    global looks
    looks += 1
    return left[0] <= right[0]              # on the same day the left one goes first

def merge(left, right):
    album, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if may_go_first(left[i], right[j]):
            album.append(left[i])
            i += 1
        else:
            album.append(right[j])
            j += 1
    return album + left[i:] + right[j:]     # one of these two rests is empty

if __name__ == "__main__":
    luz = [(1, "Luz"), (2, "Luz"), (5, "Luz"), (9, "Luz")]
    ferdinand = [(3, "Ferdinand"), (5, "Ferdinand"), (6, "Ferdinand"), (8, "Ferdinand")]
    for day, who in merge(luz, ferdinand):
        print("June", day, who)
    print(looks, "looks")
