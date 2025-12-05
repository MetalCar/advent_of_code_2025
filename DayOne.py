def get_rotations():
    rotations = []
    with open("inputDayOne.txt") as f:
        for x in f:
            rotations.append(x)
    return rotations

def rotate_dial(rotations, dial_start_count):
    current_dial = dial_start_count
    count_dial_hits_zero = 0

    for pick in rotations:
        direction = pick[0]
        click_count = int(pick.replace("R", "").replace("L", ""))

        for i in range(click_count):
            if direction == "R":
                current_dial += 1
            elif direction == "L":
                current_dial -= 1

            if current_dial > 99:
                current_dial = 0
            elif current_dial < 0:
                current_dial = 99

            if current_dial == 0:
                count_dial_hits_zero += 1


    print("during this rotation, it points at 0 " + str(count_dial_hits_zero) + " times")

picks = get_rotations()
# picks = ["L68", "L30", "R48", "L5", "R60", "L55","L1", "L99", "R14", "L82"]

rotate_dial(picks, 50)