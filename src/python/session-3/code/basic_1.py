'''  
this first basic module of python 
 
 
fun_1: get_info

'''




def get_info(name: str, age: int ):
    '''  function for person information get the name and age and 
        return back again to user
        
        Args:
            param_1:name get the name of person
            type_param_1: str 
            param_2:age get the age from usr 
            type_param_2: int
            
            return: this function return the name and age
            type_return:str
    
    '''
    return f"my name is {name}, age is {age}"

def main():
    print("calc app")
    print("==================")

    print("1 add")
    print("2 sub")
    print("3 div")
    print("4 multiply")
    choice = input("enter choice 1 - 2 - 3 - 4")
    num_1 = float(input("Enter first num"))
    num_2 = float(input("Enter second num"))

    if choice == '1':
        print(f"first num{num_1}, second num {num_2}", add(num_1, num_2))
    elif choice == '2':
        print(f"first num{num_1}, second num {num_2}", sub(num_1, num_2))
    elif choice == '2':
        print(f"first num{num_1}, second num {num_2}", div(num_1, num_2))

    elif choice == '2':
        print(f"first num{num_1}, second num {num_2}", multiply(num_1, num_2))  