# Exercise 3: a function moves to another module, and after each step everything still runs.
import os, subprocess, sys, tempfile

START = {"payment.py": "def balance(card):\n    return {'G-7': 3000}[card]\n",
         "giftcards.py": "",
         "checkout.py": "from payment import balance\nprint('checkout', balance('G-7'))\n",
         "mails.py": "from payment import balance\nprint('mails', balance('G-7'))\n"}
STEPS = [("start", {}),
         ("1 move it, the old address forwards", {"giftcards.py": START["payment.py"], "payment.py": "from giftcards import balance\n"}),
         ("2 checkout uses the new address", {"checkout.py": START["checkout.py"].replace("payment", "giftcards")}),
         ("3 mails uses it too", {"mails.py": START["mails.py"].replace("payment", "giftcards")}),
         ("4 the old address goes", {"payment.py": ""})]
with tempfile.TemporaryDirectory() as folder:
    files = {}
    for title, change in STEPS:
        files.update({**START, **change} if not files else change)
        for name, text in files.items():
            with open(os.path.join(folder, name), "w") as f:
                f.write(text)
        old = [n for n in ("checkout.py", "mails.py") if "from payment" in files[n]]
        out = [subprocess.run([sys.executable, "-B", os.path.join(folder, n)], capture_output=True, text=True, check=True).stdout.strip()
               for n in ("checkout.py", "mails.py")]
        assert out == ["checkout 3000", "mails 3000"]
        print(f"{title:36} runs, {len(old)} at the old address")
