def format_name():
    f_name = input("Enter your first name: ")
    l_name = input("Enter your last name: ")
    return f_name, l_name

def title():
    title_case = format_name()
    print(title_case[0])

title()