import os
import platform
import socket
from datetime import datetime
import getpass

print("---- SYSTEM INFO ----")

print("Date & Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("Hostname:", socket.gethostname())
print("Python Version:", platform.python_version())
print("Current User:", getpass.getuser())

files = os.listdir('.')
print("\nFiles in Directory:")
for f in files:
    print("-", f)

print("\nTotal Files:", len(files))

name = input("\nEnter your name: ")
print("Hello,", name, "! 🚀")
