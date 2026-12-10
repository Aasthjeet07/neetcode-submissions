def add_two_numbers() -> int:
    user_inpt = input()
    numbers = [int(x) for x in user_inpt.split(",")]
    return sum(numbers)




# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
