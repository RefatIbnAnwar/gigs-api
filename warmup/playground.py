name = "Refat"
rates = [40, 49, 70]

print(f"Hello {name}")

for rate in rates:
    if rate > 50:
        print(f"{rate} is high")
    elif rate == 50:
        print("exactly 50")
    else:
        print(f"{rate} is low")


for i in range(3):
    print(i)


for i, rate in enumerate(rates):
    if rate % 2 == 0:
        print(f"{i} {rate}")

is_remote = True and not False
