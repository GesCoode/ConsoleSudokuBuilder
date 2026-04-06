import random

def createsudo(sudo):
    for x in range(81):
        sudo.append(x + 100)

def output(sudo):
    for y in range(9):
        templine = []
        for z in range(9):
            templine.append(sudo[z + y * 9])

        print(templine)

def start(sudo,order):
    for a in range(3):
        correct = 0
        squarelist = []
        tempused = []

        square = order[a]

        high = int(square / 3)
        side = square % 3

        for m in range(3):
            for l in range(3):
                coor = high * (9 * 3) + side * 3 + l + m * 9
                squarelist.append(coor)

        while correct < 9:
            rand = random.randint(1, 9)

            if rand in tempused:
                pass

            else:
                tempused.append(rand)
                appendcoor = squarelist[correct]
                sudo.pop(appendcoor)
                sudo.insert(appendcoor, rand)
                correct += 1

def coor(square):
    squarelist = []
    high = int(square / 3)
    side = square % 3
    for m in range(3):
        for l in range(3):
            coord = high * (9 * 3) + side * 3 + l + m * 9
            squarelist.append(coord)

    return squarelist