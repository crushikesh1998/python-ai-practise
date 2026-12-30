def calculate_margin(revenue,expense):
    profit = revenue - expense
    margin = profit * 100 / revenue
    return margin
margin = calculate_margin(30,10)
print(f'{margin :.2f}')

def calculate_margin_and_profit(revenue :float,expenses : float) -> float: #type hint
    profit = revenue - expenses
    margin = profit * 100 /revenue
    return profit ,margin

profit_and_margin = calculate_margin_and_profit(40,10)
print(profit_and_margin)

# it accepts n number of argument
def cal_total_expense(*args):
    return sum(args)

total =cal_total_expense(2,3,4,5,6,7,8)
print(total)

# kargs

def total_expenses(**kargs):
    print(kargs)
expense = total_expenses(rent =11111,bill=1000)
print(expense)


#
def total_expensess(**kargs):
    total = 0
    for  key,value in kargs.items():
        total +=value
    return total
expenses = total_expensess(rent =11111,bill=1000)
print('total :',expenses)


