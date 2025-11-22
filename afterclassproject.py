def find_all_substrings(string):
    substrings = []
    n = len(string)

    for i in range(n):
        for j in range(i, n):
            substrings.append(string[i : j + 1])
    return substrings

string = input("Enter the string:")
result_substrings = find_all_substrings(string)
print(result_substrings)
