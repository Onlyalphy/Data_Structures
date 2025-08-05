# Step 1: Create an empty list called my_list
my_list = []

# Step 2: Append the elements 10, 20, 30, 40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# my_list is now [10, 20, 30, 40]

# Step 3: Insert the value 15 at the second position (index 1)
my_list.insert(1, 15)
# my_list is now [10, 15, 20, 30, 40]

# Step 4: Extend my_list with another list [50, 60, 70]
my_list.extend([50, 60, 70])
# my_list is now [10, 15, 20, 30, 40, 50, 60, 70]

# Step 5: Remove the last element from my_list
my_list.pop()
# my_list is now [10, 15, 20, 30, 40, 50, 60]

# Step 6: Sort my_list in ascending order
my_list.sort()
# my_list is still [10, 15, 20, 30, 40, 50, 60]

print(f"The list is: {my_list}")

# Step 7: Find and print the index of the value 30 in my_list
print(my_list.index(15))
# Output: 3