from .core import FinalDevis, UserInput

def format_devis(user_input: UserInput, final_devis: FinalDevis) -> str:
    return (f"--------------------------------------------------\n"
            f"--------------------DEVIS FINAL-------------------\n"
            f"--------------------------------------------------\n"
            f"Coût fixe mensuel (fixed_cost): {user_input['fixed_cost']}\n"
            f"Coût variable par user (cost_per_user): {user_input['cost_per_user']}\n"
            f"Nombre d’utilisateurs (num_users): {user_input['num_users']}\n"
            f"Marge cible (target_margin): {user_input['target_margin']}\n"
            f"Prix marché max par user (max_market_price): {user_input['max_market_price']}\n"
            f"--------------------------------------------------\n"
            f"Coût minimum par utilisateur : {final_devis['cost_min_user']:.2f} €\n"
            f"Prix théorique : {final_devis['price_theoretical']:.2f} €\n"
            f"Prix utilisateur : {final_devis['price_user']:.2f} €\n"
            f"Total mensuel : {final_devis['total_monthly']:.2f} €\n"
            f"--------------------------------------------------\n")
    

def print_devis(user_input: UserInput, final_devis: FinalDevis) -> None:
    print(format_devis(user_input, final_devis))