def part1():
    dial_position = 50
    how_many_zero = 0
    # read input file
    with open("day1/input.txt", "r") as file:
        lines = file.readlines()
    
    step = 0

    # process lines
    for line in lines:
        # First, if go Left replace by negative, else strip R
        step = int(line.strip().replace("L", "-").replace("R", ""))
        
        # Now move the dial
        dial_position += step

        dial_position %= 100

        if dial_position == 0:
            how_many_zero += 1

    print(f"Number of times dial hit 0: {how_many_zero}")

def part2():
    dial_position = 50
    how_many_zero = 0
    # read input file
    with open("day1/input.txt", "r") as file:
        lines = file.readlines()

    # process lines
    for line in lines:
        step = int(line.replace("L", "-").strip("R\n"))
        
        # Count crossings before moving
        if step > 0:
            how_many_zero += (dial_position + step) // 100
        else:
            if dial_position == 0:
                how_many_zero += (-step) // 100
            elif -step >= dial_position:
                how_many_zero += (-step - dial_position) // 100 + 1
        
        # Now move the dial
        dial_position += step
        dial_position %= 100

    print(f"Number of times dial hit 0: {how_many_zero}")

if __name__ == "__main__":
    part2()