"""What is inside GitHub's id PR_kwDOABPHjc8AAAABZqJVaw? Run: python3 node_id.py"""
import base64
prefix, text = "PR_kwDOABPHjc8AAAABZqJVaw".split("_")
data = base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))
print("bytes:", data.hex(" "))
assert data[0] == 0x93 and data[2] == 0xCE and data[7] == 0xCF      # MessagePack: a list of 3, a 4-byte and an 8-byte number
print("93       a list with three entries follows")
print(f"{data[1]:02x}       the first entry: {data[1]}")
print(f"ce ...   a number of 4 bytes: {int.from_bytes(data[3:7], 'big')}, the id of the repository")
print(f"cf ...   a number of 8 bytes: {int.from_bytes(data[8:16], 'big')}, not the id 7233601749 of the same thing as an issue")
