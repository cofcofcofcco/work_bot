arr =[2,2,2,2,2]
max = arr[0]
i_max = 0

arr_i_max = []
arr_i_max = [0]

for i in range(len(arr)):
    if arr[i]==max and i!=0:
        arr_i_max.append(i)

    if arr[i]>max:
        max = arr[i]
        i_max = i
        arr_i_max = []
        arr_i_max.append(i)
    
    

print(f"max = {max}, i_max = {i_max}, arr_i_max = {arr_i_max}")


