

my_l = []
while text := input():
    my_l.append(text)

text_index = [ord(x[0]) for x in my_l]

flag = False
for num in range(len(my_l) - 1):
    if my_l[num] <= my_l[num + 1]:
        flag = True
    else:
        print(my_l[num + 1])
        break

for num in range(len(my_l) - 1):
    if my_l[num] >= my_l[num + 1]:
        flag = True
    else:
        print(my_l[num + 1])
        break

if flag:
    print('DONE!')