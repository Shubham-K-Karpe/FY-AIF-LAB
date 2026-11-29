print("SMART HOME AUTOMATION")

dark = input("Is it dark? (yes/no): ")
motion = input("Is motion detected? (yes/no): ")
temperature = int(input("Enter temperature: "))
door = input("Is the door open? (yes/no): ")

if dark == "yes" and motion == "yes":
    print("Light: ON")
else:
    print("Light: OFF")

if temperature > 30:
    print("Fan: ON")
else:
    print("Fan: OFF")

if door == "yes":
    print("Security Alarm: ON")
else:
    print("Security Alarm: OFF")

