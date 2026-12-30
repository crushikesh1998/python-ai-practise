students ={
    "Aarav" :[80,90,75],
    "Priya" :[72,68,78],
    "Rohan" :[45,52,48],
    "Sneha" :[95,92,98],
    "Manish" :[60,65,70],
}


#calculate each students avg score and print it in the Format eg aarav:80.54
#Find the topper of the class (highedt avg) and print  their name and score
# Calculate the class avg across all students 

if not students:
    print("No student record available !!")
else :

    for name,scores in students.items():
        if not scores:
            print(f"{name} : No score available ")
            continue
        if any(s < 0 or s >100 for s in scores):
            print(f"Invalid Score detection")
            continue

        avg_score = round(sum(scores)/len(scores),2)
        print(f"{name} : {avg_score :.2f}")

        if avg_score >=80:
            print(f"{name} =>  got distinction")
        elif avg_score >=60:
            print(f"{name} =>  got passed")
        else:
            print(f"{name} =>  need improvement")


//////////////////////////

students = {
    "aarav": [80, 85, 76.62],
    "priya": [90, 92, 88],
    "rohan": [75, 80, 79],
    "neha": [90, 90, 90],  # Tied topper
    "kabir": []            # Edge case: student with no scores yet
}

# Edge Case 1: Empty students dictionary
if not students:
    print("No student records found.")
else:
    toppers = []
    highest_avg = -1.0
    total_class_avg = 0.0
    valid_students_count = 0

    for name, scores in students.items():
        # Edge Case 2: Student has an empty list of scores (prevents ZeroDivisionError)
        if not scores:
            print(f"{name}: No scores available (skipped)")
            continue

        # Edge Case 3: Out-of-range scores (below 0 or above 100)
        if any(s < 0 or s > 100 for s in scores):
            print(f"{name}: Invalid score detected (must be 0-100, skipped)")
            continue

        # Round to 2 decimal places so displayed ties match actual ties
        avg_score = round(sum(scores) / len(scores), 2)
        print(f"{name}:{avg_score:.2f}%")

        # Performance categorization
        if avg_score >= 80:
            print(f"  -> {name} got distinction")
        elif avg_score >= 60:
            print(f"  -> {name} is pass")
        else:
            print(f"  -> {name} needs improvement")

        # Accumulate class totals only for valid students
        total_class_avg += avg_score
        valid_students_count += 1

        # Edge Case 4: Tied toppers
        if avg_score > highest_avg:
            highest_avg = avg_score
            toppers = [name]
        elif avg_score == highest_avg:
            toppers.append(name)

    # Edge Case 5: Dictionary had students, but none had valid scores
    if valid_students_count == 0:
        print("\nNo valid student scores available to calculate topper or class average.")
    else:
        class_avg = total_class_avg / valid_students_count
        print(f"\nTopper(s): {', '.join(toppers)} ({highest_avg:.2f}%)")
        print(f"Class Average: {class_avg:.2f}%")
