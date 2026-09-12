mylist = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
complete_list = [j for i in mylist for j in i]
evens = [j for i in mylist for j in i if j % 2 == 0]

# for i in mylist:
#     for j in i:
#         if(j % 2 == 0):
#             evens.append(j)
#         comlete_list.append(j)

print(complete_list)
print(evens)