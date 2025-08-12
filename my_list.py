# Step 1: Create an empty list called my_list
my_list = []

# Step 2: Append elements 10, 20, 30, 40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# After Step 2: my_list = [10, 20, 30, 40]

# Step 3: Insert 15 at the second position (index 1)
my_list.insert(1, 15)
# After Step 3: my_list = [10, 15, 20, 30, 40]

# Step 4: Extend the list with [50, 60, 70]
my_list.extend([50, 60, 70])
# After Step 4: my_list = [10, 15, 20, 30, 40, 50, 60, 70]

# Step 5: Remove the last element (70)
my_list.pop()
# After Step 5: my_list = [10, 15, 20, 30, 40, 50, 60]

# Step 6: Sort the list in ascending order
my_list.sort()
# After Step 6: my_list = [10, 15, 20, 30, 40, 50, 60]

# Step 7: Find and print the index of 30
index_of_30 = my_list.index(30)
print(index_of_30)  # Output: 3