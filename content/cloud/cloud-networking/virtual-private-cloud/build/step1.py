"""Step 1: Wanda's book. Two companies, the same extension, two different desks."""
BAKERY, LAWYERS = 5140, 9001            # the number of each customer's network
BOOK = {                                # (network, address) -> floor, that is: which host
    (BAKERY,  "10.40.12.7"):  "floor 2",    # Iris, the checkout
    (BAKERY,  "10.40.96.15"): "floor 7",    # Rosa, the orders database
    (LAWYERS, "10.40.96.15"): "floor 7",    # Mr. Falk, same address, even the same host
    (LAWYERS, "10.40.12.7"):  "floor 9",    # his assistant
}

if __name__ == "__main__":
    for network in (BAKERY, LAWYERS):
        for address in ("10.40.12.7", "10.40.96.15"):
            print(network, address, "->", BOOK[network, address])
    print(len(BOOK), "entries,", len({address for _, address in BOOK}), "different addresses")
