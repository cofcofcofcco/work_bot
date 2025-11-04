scores = {
        "Григорій Брусилов": 0,
        "Володимир Вернадський": 2,
        "Ілля Мечников": 0,
    }

def define_max(scores):
    arr = []
    for el in scores:
        print(f"{el},{scores[el]}")
        arr.append(scores[el])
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
    return arr_i_max
    
# print()
arr_i_max = define_max(scores)
if len(arr_i_max)==1:
    answer= "Звичайна відповідь із діячем"
else:
    answer="Уточнюючі питання"
print(answer)


