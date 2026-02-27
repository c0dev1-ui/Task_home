
def sort_by_length(arr):
   
    return sorted(arr, key=len)


user_input = input("Введите массив строк, разделенных пробелами: ")
arr = user_input.split()


sorted_arr = sort_by_length(arr) 

print(f"Исходный массив: {arr}")
print(f"Отсортированный массив: {sorted_arr}")

if len(sorted_arr) > 0:
    print(f"Самая короткая строка: '{sorted_arr[0]}'")
    print(f"Самая длинная строка: '{sorted_arr[-1]}'")
