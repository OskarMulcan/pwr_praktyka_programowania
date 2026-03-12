def Add(numbers):
    numbers = numbers.replace(',', ' ')
    numbers = numbers.replace('\n', ' ')
    print(numbers)
    try:
        [int(s) for s in numbers.split()]
    except:
        return ValueError
    if not isinstance(numbers, str):
        return ValueError
    if numbers == "":
        return 0
    return(sum([int(s) for s in numbers.split() if s.isdigit()]))

print(Add("TEST, 12 , 21"))
