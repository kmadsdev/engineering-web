# One thread, and the account is still overdrawn. Run: python3 oneloop.py
import asyncio

async def limit_service(): await asyncio.sleep(0.005)      # 5 ms in which anybody else may run

async def withdraw(name, again):
    global balance
    if balance < 80: return print(f"  {name} refused")
    await limit_service()
    if again and balance < 80: return print(f"  {name} refused after the wait")
    balance -= 80                                          # no await since the last check
    print(f"  {name} paid, balance {balance}")

async def main():
    global balance
    for again in (False, True):
        balance = 100
        print("check once, then wait" if not again else "check again after the wait")
        await asyncio.gather(withdraw("Caspar", again), withdraw("Ngozi", again))

asyncio.run(main())
