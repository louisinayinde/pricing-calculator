from .core import UserInput

def get_positive_int(prompt: str) -> int:
    while True: 
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            else:
                print("Please enter a positive integer.")
        except ValueError:
            print("Invalid input. Please enter a positive integer.")

def interface(user_input: UserInput) -> UserInput: 
    user_input["fixed_cost"] = str(get_positive_int("Enter the fixed monthly cost (fixed_cost): "))
    user_input["cost_per_user"] = str(get_positive_int("Enter the variable cost per user (cost_per_user): "))
    user_input["num_users"] = str(get_positive_int("Enter the number of users (num_users): "))
    user_input["target_margin"] = str(get_positive_int("Enter the target margin (target_margin): "))
    user_input["max_market_price"] = str(get_positive_int("Enter the maximum market price per user (max_market_price): "))
    return user_input
    
def print_user_input(user_input: UserInput) -> None:
    print("\nYou entered the following values:")
    for key, value in user_input.items():
        print(f"{key}: {value}")

def user_interface() -> UserInput:
    user_input: UserInput = {}
    print("Welcome to the calculator!")
    user_input = interface(user_input)
    print_user_input(user_input)
    return user_input