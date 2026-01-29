import array as arr

arrray_num = arr.array('i', [1,3,5,3,7,9,3 ])
print("Orignal array:"+str(arrray_num))

print("Number of occurrences of 3:"+str(arrray_num.count(3)))

arrray_num.reverse()
print("Reverse order of the items")
print(str(arrray_num))