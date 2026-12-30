"""Exercise 1: Saturday. 23 children get their deposit back, one broke a lamp. Run: python3 ex1.py"""
import step5

camp = step5.two_days()
camp.post("Sat", "23 deposits back, 20 kept for a lamp", owed_to_parents=480, deposits=-460, repairs=-20)
camp.show()
