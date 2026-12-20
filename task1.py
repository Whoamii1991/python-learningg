

my_l = []
while text := input():
    my_l.append(text)

if my_l[0] > my_l[1]:
    for el in range(len(my_l) - 1):
        if my_l[el] >= my_l[el + 1]:
            continue
        else:
            print(my_l[el + 1])
            break
    print('DONE!')
else:
    for el in range(len(my_l) - 1):
        if my_l[el] <= my_l[el + 1]:
            continue
        else:
            print(my_l[el + 1])
            break
    print('DONE!')

