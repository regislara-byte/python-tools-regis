import os
import platform

print("VAXINX Automation Tool Initialized")
print("-" * 40)

print("System Information:")
print("OS:", platform.system())
print("Version:", platform.version())
print("Machine:", platform.machine())

print("\nCurrent Directory Files:")
for file in os.listdir():
    print("-", file)
