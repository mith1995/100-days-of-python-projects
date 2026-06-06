def my_function():
    for i in range(1, 21):
        if i == 20:
            print("You got it")


my_function()

# Describe the Problem - Write your answers as comments:
# 1. What is the for loop doing?
#  => for loop in python run code while condition is not completed means in range function running loop over and over while condition not completed
# 2. When is the function meant to print "You got it"?
#  => When variable i value is 20 so, condition will be check and execute the code in side if condition
# 3. What are your assumptions about the value of i?
#  => in the range function input the (1, 20) means loop start on the 0 index and run to the 19. It not included the 20 so, condition not  satisfy
