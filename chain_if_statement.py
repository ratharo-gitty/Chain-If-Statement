# A Program to check for grade level 



'''
RULE 

A: 95-100 
B: 85-94
C: 75-84        
D: 65-74
E: 55-64
F: below 55
'''

output_msg = open("output.txt", "w")

# Get user input for score
score = int(input("Enter your score (0-100): "))

# Determine grade level
if 95 <= score <= 100:
    grade = "A"
elif 85 <= score <= 94:
    grade = "B"
elif 75 <= score <= 84:
    grade = "C"
elif 65 <= score <= 74:
    grade = "D"
elif 55 <= score <= 64:
    grade = "E"
elif 0 <= score <= 54:
    grade = "F"
else:
    grade = "Invalid score. Please enter a score between 0 and 100."





# Write result to file
output_msg.write("RESULT\n" + "="*20 + "\n" + "Your grade level is: " + grade + "\n")
output_msg.close()



print(grade)
print("Your grade level is:", grade)
