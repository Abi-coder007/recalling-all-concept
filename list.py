my_list = [1,2,7,7,7,3,4,5]
print(my_list)
my_list.append(6)
print(my_list)
my_list.insert(0,0)
print(my_list)
my_list.remove(6)
print(my_list)
my_list.pop()
print(my_list)
my_list.pop(4)
print(my_list)
my_list.remove(7)
print(my_list)


'''
O/P

[1, 2, 7, 7, 7, 3, 4, 5]
[1, 2, 7, 7, 7, 3, 4, 5, 6]
[0, 1, 2, 7, 7, 7, 3, 4, 5, 6]
[0, 1, 2, 7, 7, 7, 3, 4, 5]
[0, 1, 2, 7, 7, 7, 3, 4]
[0, 1, 2, 7, 7, 3, 4]
[0, 1, 2, 7, 3, 4]
'''