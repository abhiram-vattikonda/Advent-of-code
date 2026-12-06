

with open('inp5.txt', 'r') as f:
    lines = f.readline().strip()

buttons = [x[1:-1] for x in lines.split()]

# print(buttons)

def append(num: int, val: str):
    num = str(num)
    num += val
    return int(num)

def mul(num: int, val: str):
    num *= int(val)
    return num

def div(num: int, val: str):
    num //= int(val)
    return num

def replce(num: int, val: str):
    a, b = val.split('->')
    num = str(num)
    k = ""
    for p in num:
        if p == a:
            k += b
            continue

        k += p

    return int(k)

def octc(num: int):
    return int(str(oct(num))[2:])

def bksp(num :int):
    return int(str(num)[:-1])  if num >= 10 else 0 

def change_num(num :int, button :str):
    if button[0] == '*':
        return mul(num, button[1])
    elif button[0] == '/':
        return div(num, button[1])
    elif button.find("->") != -1:
        return replce(num, button)
    elif button == 'oct':
        return octc(num)
    elif button == 'bksp':
        return bksp(num)
    else:
        return append(num, button)

times1 = set()

def rec1(num, buttons, depth):
    sum = 0
    if depth == 4:
        return

    for button in buttons:
        new_num = change_num(num, button)
        times1.add(new_num)
        rec1(new_num, buttons, depth+1)
        
times2 = set()
    
# def rec2(num, bs):
#     if num in times2:
#         print("num in times two")
#         return

#     times2.add(num)
#     # print(bs)
#     print(sum(times2))
#     for button in buttons:
#         new_num = change_num(num, button)
#         bs += button
#         if len(str(new_num)) <= 4:
#             rec2(new_num, bs)

#         bs = bs[:-len(button)]
 

def stack2 (buttons):
    stack = [0]
    sum = 0


    while len(stack):
        n = stack.pop()
        times2.add(n)
        sum += n

        for button in buttons:
            new_num = change_num(n, button)
            if new_num in times2: continue
            if len(str(new_num)) > 4:   continue
            stack.append(new_num)

    print(sum)


rec1(0, buttons, 1)
print("Part 1: ", sum(times1))

# rec2(0, "")
stack2(buttons)
print("Part 2: ", sum(times2))

