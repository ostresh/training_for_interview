
'''def multiply_and_log(*args, **kwargs):
    
    result = 1
    for num in args:
        result = result*num
    print(f'Произведение чисел: {result}')
    
    for key, value in kwargs.items():
        print(f'{key} : {value}')
    
multiply_and_log(2, 3, 4, name="Test", flag=True)'''


def validate_and_calculate(*args, **kwargs):
    result = {}
    
    sum = 0
    for num in args:
        if str(num).isdigit():
            sum += num
    result['sum'] = sum
    
    words = [f'{value}' for key, value in kwargs.items()]
    result['words'] = '{} {}'.format(str(words[0]), str(words[1]))
    
    print(result)
            

validate_and_calculate(10, 20, "oops", 30, prefix="Hello", suffix="World")