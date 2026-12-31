"""Merge sort from the top: split in the middle, sort both halves, merge them."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step1

def sort(photos):
    if len(photos) < 2:
        return photos
    middle = (len(photos) + 1) // 2
    return step1.merge(sort(photos[:middle]), sort(photos[middle:]))

if __name__ == "__main__":
    print(*(day for day, _ in sort([(d, "") for d in (5, 2, 9, 1, 5, 6, 3, 8)])), "after", step1.looks, "looks")
