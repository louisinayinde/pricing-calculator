from calculator import user_interface, calculate, print_devis
from calculator import UserInput, FinalDevis

def main():
    user_input: UserInput = user_interface()
    final_devis: FinalDevis = calculate(user_input)
    print_devis(user_input, final_devis)

if __name__ == "__main__":
    main()
    
