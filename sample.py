print("Hello world")

def even():
    for i in range(10):
        if i%2==0:
            print("Odd : ", i)

even()

def odd():
    for i in range(10):
        if i%2!=0:
            print("Odd : ", i)

odd()

def fatorial():
    fact = 1
    for i in range(5):
        fact *= i
    print(fact)

odd()

def sum_off_num():
    total = 0
    for i in range(5):
        total += i
    print(total)

sum_off_num()
