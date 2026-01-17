
def sort_0_1_2(arr, arr_size):
    mini = 0
    medium = 0
    large = arr_size - 1

    while medium <= large:
        if arr[medium] == 0:
            arr[mini], arr[medium] = arr[medium], arr[mini]
            mini += 1
            medium += 1
        
        elif arr[medium] == 1:
            medium += 1
        
        else:
            arr[medium], arr[large] = arr[large], arr[medium]
            large -= 1

arr = [0, 1, 1, 0, 1, 2, 1, 2, 0, 0, 0, 1]
arr_size = len(arr)

print(arr)
sort_0_1_2(arr, arr_size)
print(arr)