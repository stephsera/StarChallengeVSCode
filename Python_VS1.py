print("challenge 1")
for i in range(3):
    for r in range(3):
        print(" * ", end='')
    print()

print("challenge 2") 

for i in range (3):
    for j in range(3):
        if i % 2 and j %2:
            print("   ", end = " ")
        else:
            print(" * ", end = " ")
    print()

print("challenge 3")

for i in range (3):
    for j in range(3):
        if i==j or i+j==2:
            print(" * ", end = " ")
        else: print("   ", end = " ")
    print()