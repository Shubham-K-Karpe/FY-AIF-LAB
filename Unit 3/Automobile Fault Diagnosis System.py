print("AUTOMOBILE FAULT DIAGNOSIS SYSTEM")

noise = input("Is there engine noise? (yes/no): ")
overheating = input("Is the engine overheating? (yes/no): ")
battery = input("Is the battery weak? (yes/no): ")

if noise == "yes" and overheating == "yes":
    print("Possible Fault: Engine Problem")

elif overheating == "yes":
    print("Possible Fault: Cooling System Problem")

elif battery == "yes":
    print("Possible Fault: Battery Problem")

elif noise == "yes":
    print("Possible Fault: Engine Noise Problem")

else:
    print("No major fault detected.")

