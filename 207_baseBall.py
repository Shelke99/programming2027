def baseBallGame(operations):
    record = []
    for op in operations:
        if op == '+':
            record.append(record[-1] + record[-2])
        elif op == 'D':
            record.append(record[-1] * 2)
        elif op == 'C':
            record.pop()
        # elif op == 'X':
        #     record.append(int(X))
        else:
            record.append(int(op))
    return sum(record)
print(baseBallGame(['5','3','+', 'D', 'C']))