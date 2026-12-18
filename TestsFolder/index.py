import time

print("=" * 45)
print("       YOU ARE WELCOME HERE")
print("=" * 45)

name = input("\nPlease enter your name: ")

print("\nProcessing", end="")
for i in range(3):
    time.sleep(0.5)
    print(".", end="", flush=True)

print("\n")

print("=" * 45)
print(f"   Welcome, {name.title()}!")
print("   We are delighted to have you here.")
print("   Let's make something amazing today!")
print("=" * 45)