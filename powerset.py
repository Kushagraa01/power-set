def printPowerSet(list, set_size):
    power_set_size = 2**set_size
    outer = 0
    inner = 0
    for outer in range(0, power_set_size):
        for inner in range(0, set_size):
           if ((outer & ( 1 << inner ))> 0):
               print(inner, end="")
        print("")
size =int(input("Enter array size:"))
list=[]
for i in range(size):
    n=int(input("Enter element:"))   
    list.append(n)

printPowerSet(set,size)
                                