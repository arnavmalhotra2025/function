#activity 2
def well_wishes(n):
    print("hello", n)
    print("how are you?")
    
well_wishes("arnav")

#activity tow
def weather_condition():
    print('the weather is pleasent in:', spring)
    print('the weather is same in', autumn)
    
spring = "nice and coesy and the flowers grow"
autumn = "all the trees convort in to red and yello and the leafs starts to fall down"
weather_condition()

#activity 3
def add(P, Q):
    return P + Q
def subtract(P, Q):
    return P - Q
def multiply(P, Q):
    return P * Q
def divide(P, Q):
    return P / Q

print("please select the operation.")
print("a. add")
print("b. subtract")
print("c. multiply")
print("d. divide")

choice = input("please enter choise(a/b/c/d):")

num_1 = int(input("please enter the first number:"))
num_2 = int(input("please enter the secont number:"))

if choice == 'a':
    print(num_1, "+", num_2, "=", add(num_1, num_2) )

elif choice == 'b':
    print(num_1, "-", num_2, "=", subtract(num_1, num_2) )

elif choice == 'c':
    print(num_1, "*", num_2, "=", multiply(num_1, num_2) ) 
    
elif choice == 'd':
    print(num_1, "/", num_2, "=", divide(num_1, num_2) )

else:
    print("this is an invalid input")
    