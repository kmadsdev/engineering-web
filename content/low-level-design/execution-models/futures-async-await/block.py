# Stephen Cleary's hang, rebuilt with one thread for the window. Run: python3 block.py
import asyncio
import concurrent.futures
import threading


def loop_in_a_thread(name):
    loop = asyncio.new_event_loop()
    threading.Thread(target=loop.run_forever, name=name, daemon=True).start()
    return loop


window, library = loop_in_a_thread("window"), loop_in_a_thread("library")


async def get_json():
    await asyncio.sleep(0.1)                         # the call over the network
    return "the answer"                              # this line has to run on the loop that began the function


def click_and_wait(loop):                            # a button's callback: runs on the window's thread and sits down there
    ticket = asyncio.run_coroutine_threadsafe(get_json(), loop)
    try:
        return ticket.result(timeout=2)              # C#: ticket.Result, without any time limit
    except concurrent.futures.TimeoutError:
        ticket.cancel()
        return "hung: nothing for 2 seconds"


async def click():
    return await get_json()


def press(function, *args):
    """Presses the button: puts the callback on the window's thread, and waits for it out here."""
    done = concurrent.futures.Future()
    window.call_soon_threadsafe(lambda: done.set_result(function(*args)))
    return done.result(timeout=5)


print("sits down, and the rest needs the same thread:", press(click_and_wait, window))
print("sits down, and the rest runs on another thread:", press(click_and_wait, library))
print("awaits:", asyncio.run_coroutine_threadsafe(click(), window).result(timeout=5))
