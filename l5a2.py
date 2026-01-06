num_largest = int(input("Enter a largest no.: "))
num_smallest = int(input("Enter a smallest no.: "))

while (num_smallest):
    num_store = num_smallest
    num_smallest = num_largest % num_smallest
    num_largest = num_store

print("HCF is: ",num_largest)
