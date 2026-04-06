import random
from Utils import output, start, createsudo, coor

def sudoku(value):
    #info
    sudo = []
    order = [0,4,8,2,6,1,3,5,7]
    count = 0

    #Code
    createsudo(sudo)

    start(sudo,order)

    for a in range(3,10):
        if count == 40:
            break
        if a == 9:
            value = 1
            return value
        backup = sudo.copy()
        match = 0
        square = order[a]
        coorlist = coor(square)

        while match == 0:
            if (count == 40):
                break
            count += 1
            correct = 0
            error = 0

            tempused = []
            tempused.clear()
            sudo.clear()
            sudo = backup.copy()

            while correct < 9 and error < 100:
                checkcoor = coorlist[correct]
                tempy = []
                tempy.clear()
                tempx = []
                tempx.clear()

                rand = random.randint(1, 9)

                for h in range(9):
                    collumn = checkcoor % 9 + 9 * h
                    tempy.append(sudo[collumn])

                for j in range(9):
                    row = checkcoor - (checkcoor % 9) + j
                    tempx.append(sudo[row])

                print(f'number to add: {rand} '
                      f'to position: {checkcoor} '
                      f'saved grid positions: {tempused} '
                      f'saved x: {tempx} '
                      f'saved y: {tempy} '
                      f'count: {count} '
                      f'a: {a}')
                output(sudo)

                if rand in tempy or rand in tempx:
                    error += 1
                    pass

                elif rand in tempused:
                    error += 1
                    pass

                else:
                    tempused.append(rand)
                    sudo.pop(checkcoor)
                    sudo.insert(checkcoor, rand)
                    correct += 1

            if correct == 9:
                match = 1

    output(sudo)