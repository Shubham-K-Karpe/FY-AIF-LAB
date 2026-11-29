print("WAREHOUSE ROBOT TASK PLANNER")

packages = ["Package A", "Package B", "Package C"]

x = [2, 5, 1]
y = [3, 1, 6]

completed = ["no", "no", "no"]

current_x = 0
current_y = 0

print("\nRobot starts at (0,0)")

while completed[0] == "no" or completed[1] == "no" or completed[2] == "no":

    min_distance = 999
    nearest = -1

    for i in range(3):

        if completed[i] == "no":

            distance = abs(x[i] - current_x) + abs(y[i] - current_y)

            if distance < min_distance:
                min_distance = distance
                nearest = i

    print("Robot delivers:", packages[nearest])
    print("Distance travelled:", min_distance)

    current_x = x[nearest]
    current_y = y[nearest]

    completed[nearest] = "yes"

print("\nAll packages delivered successfully!")
print("Robot planning completed.")

