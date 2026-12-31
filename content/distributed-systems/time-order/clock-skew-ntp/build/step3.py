# Step 3: a hill. Nine minutes up, one minute there, three minutes down: here 0.9, 0.1 and 0.3 seconds.
from step2 import ask, serve

if __name__ == "__main__":
    offset, delay = ask(serve(ahead=1.0, up=0.9, there=0.1, down=0.3))
    print(f"measured offset {offset:.1f} s, on the road {delay:.1f} s")
    print(f"so the true offset lies between {offset - delay/2:.1f} and {offset + delay/2:.1f} s. It is 1.0 s")
    print(f"error {offset - 1.0:.1f} s = (0.9 - 0.3) / 2")
