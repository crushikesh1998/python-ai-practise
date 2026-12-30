students ={
    "Aarav" :[80,90,75],
    "Priya" :[72,68,78],
    "Rohan" :[45,52,48],
    "Sneha" :[95,92,98],
    "Manish" :[60,65,70],
}

# Q1  Calculagte each students avg score and  print  it in this  format  Arav:84.33
highest_avg = 0
topper ={}
for names,marks in students.items():
    avg_score = round(sum(marks)/len(marks),2)
    # print(f"{names} : {avg_score :.2f}")

# Q2: Classify each students based on their average 80 and abov => topper  60 to 70 => pass , below 60 => need improvement

    if avg_score >=  80:
        print(f"{names} : {avg_score}  is topper")
    elif  avg_score <= 70 :
        print(f"{names} : {avg_score}  is pass")
    else:
        print(f"{names} : {avg_score}  need improvement")

# Q3 : Find the topper of the class(highest Avg) and print their name and score
    if avg_score > highest_avg:
        highest_avg = avg_score
        topper ={
            "name": names,
            "avg_score" : avg_score
        }
    print("The topper section ::")
    print(topper)

