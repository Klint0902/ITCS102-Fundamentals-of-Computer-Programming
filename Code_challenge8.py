rows = int(input("Enter the number of rows: "))

for k in range(rows - 1):
    for j in range(k, rows):
        print(" ", end=" ")
    
    for j in range(k):
        print("*", end=" ")
        
    for j in range(k + 1):
        print("*", end=" ")        
    print()    
    
for k in range(rows):
    for j in range(k + 1):
        print(" ", end=" ")
    
    for j in range(k, rows - 1):
        print("*", end=" ")
        
    for j in range(k, rows):
        print("*", end=" ")        
    print()    