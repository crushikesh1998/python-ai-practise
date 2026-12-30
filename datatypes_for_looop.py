revenue = [50,60,70]
expenses =[10,20,30]
# margins = []

# for  i  in range(len(revenue)):
#     profit = revenue[i] - expenses[i]
#     margin = profit * 100/ revenue[i]
#     # print(f"Margin Q{i+1} : {margin :.2f}")
#     margins.append(margin)
# print(f"{margins }")



#Dictionary

fin = { "revenue" : 50, "expenses" :10}
print(type(fin))


fin['profit'] = fin["revenue"] -fin["expenses"]

print(fin)



financials = [
    {
        "revenue" :50,
        "expenses" :10
    },
    {
        "revenue" :60,
        "expenses" :30
    },
    {
        "revenue" :220,
        "expenses" :120
    },
]


for fin in financials:
    profit = fin['revenue'] - fin['expenses']
    fin['margin'] = profit * 100 / fin['revenue']

print(financials)



#nested dictionary


financial = {
    "Q1" :     {
        "revenue" :50,
        "expenses" :10
    },
    "Q2" :    {
        "revenue" :80,
        "expenses" :30
    },
    "Q3" :    {
        "revenue" :110,
        "expenses" :60
    },
    "Q4" :    {
        "revenue" :-50,
        "expenses" :10
    },
}


for quarter , data  in financial.items():
    if data['revenue'] < 0:
        print(f"Invalid  revenue for {quarter}")
        continue
    margin = (data ['revenue'] - data['expenses'] ) /data ["revenue"] *100
    print(f"{quarter} :{margin :.2f}%")

#dict is hashmap which accsess by using key


#tuple

purple =(128,0,128)
r,g,b = purple
print(r)

yellow = (255,25,0)

mixed_color  =(purple[0] +yellow[0])//2, (purple[1] +yellow[1])//2,(purple[2]+yellow[2])//2
print(mixed_color)