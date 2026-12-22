import random
import time

max_operand = int(input("Enter the 1st number: ")) 
min_operand = int(input("Enter the 2nd number: "))

operators = ["+","-","*","/","**"]
total_problems = int(input("Enter the no of problems you want: "))

def math_function():
    right = random.randint(min_operand,max_operand)
    left = random.randint(min_operand,max_operand)
    math = random.choice(operators)
    if operators == "//" and right == 0:
        print("Zero cant be divided!")
    expression = str(right) + " " + math + " " + str(left)
    ans = eval(expression)
    return expression,ans

wrong = 0
print("------------------------------------")
input("Press Enter to start: ")
start_time = time.time()

for i in range(total_problems):
    expression , ans = math_function()
    while True:
        guess_output = input("Problem #" + " " + str(i+1) + ":" + " " + expression + " = ")
        if guess_output == str(ans):
            print("You completed !")
            break
        wrong = + 1
        #print("Your Wrong ! Try Again !")
    
end_time = time.time()
total_time = start_time - end_time

print("-----------------------------------------------")     
print("You comnpleted the solutions" + " with in " , total_time , "seconds !")




