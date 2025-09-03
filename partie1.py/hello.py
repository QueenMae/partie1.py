def produit(a, b):
    return a * b

a = 5
b = 7
print("produit =", produit(a, b))


a = 5
b = 7

if a == b:
    print("Les deux nombres sont égaux")
elif a < b:
    print("Le premier nombre est plus petit que le second")
elif a > b:
    print("Le premier nombre est plus grand que le second")

    

for numbers in range (1,13,2):
    print(numbers)




while True:
    entree = input("Veuillez entrer un mot: ")
    
    if entree == "exit":
        print("Exit")
        break





def display_square(size: 4, char: 4):
    for _ in range(size):   
        print(char * size)

