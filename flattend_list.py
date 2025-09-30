list1=[[1,2,3],[3,4],[4,5,6]]
flattend_list=[item for sublist in list1 for item in sublist]
print(flattend_list)