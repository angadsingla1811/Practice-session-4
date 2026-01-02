#Pattern making using for loop

#Dollar Pattern - Vertically
for i in range(6):
    print('$')

print("\n")

#Hashtag pattern - Horizontally
for j in range(6):
    print('#', end = " ")

print("\n")

#Asteric pattern - Horizontal + Vertical
for i in range(6):
    for j in range(4):
        print("*", end = " ")
    print("")

#Adhret pattern - 1,2,3,4,5
for i in range(6):
    print("@" * i)

#Exclamation Mark pattern - 5,4,3,2,1
for i in range(5,0,-1):
    print("!" * i)

#Number pattern - 1,22,333,4444,55555
for i in range(1, 6):
    print(str(i) * i)

#Number pattern - 55555,4444,333,22,1
for i in range(5,0,-1):
    print(str(i) * i)