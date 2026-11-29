print("IT HELPDESK TROUBLESHOOTING")

power = input("Is the power light ON? (yes/no): ")
display = input("Is the display working? (yes/no): ")
wifi = input("Is WiFi connected? (yes/no): ")

print("\nFORWARD CHAINING")

if power == "no":
    print("Fact: Power light is OFF")
    print("Conclusion: Possible power supply problem")

elif display == "no":
    print("Fact: Power is available")
    print("Conclusion: Possible display problem")

elif wifi == "no":
    print("Fact: WiFi is not connected")
    print("Conclusion: Possible network problem")

else:
    print("Conclusion: No problem detected")

print("\nBACKWARD CHAINING")

goal = input("Enter the problem to check (power/display/wifi): ")

if goal == "power":
    if power == "no":
        print("Goal proved: Power supply problem")
    else:
        print("Goal not proved")

elif goal == "display":
    if power == "yes" and display == "no":
        print("Goal proved: Display problem")
    else:
        print("Goal not proved")

elif goal == "wifi":
    if wifi == "no":
        print("Goal proved: Network problem")
    else:
        print("Goal not proved")

else:
    print("Invalid goal")

