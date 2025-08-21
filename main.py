import numpy as np

arr_1=np.arange(6)

print(arr_1)
print(type(arr_1))
print(arr_1.shape)
arr_2=np.arange(10,51,10)
print(arr_2)

arr_3=np.arange(1,10)
arr_4=arr_3.reshape(3,3)


print(arr_4)
print(arr_4[1][0])
print(arr_4[0])
column=arr_4[0:,0]
print(column)
result = arr_4[arr_4 > 4]
print(result)

# 
arr_2=np.arange(10,51,10)
print(arr_2+5)
print(arr_2*2)
print(np.mean(arr_2))
print(np.sum(arr_2))
print(np.max(arr_2))

transposed_matrix = arr_4.transpose()
print(transposed_matrix)
dot_product = np.dot(arr_4, arr_4)
print(dot_product)