def output(sudo):
    for y in range(9):
        templine = []
        for z in range(9):
            templine.append(sudo[z + y * 9])

        print(templine)

