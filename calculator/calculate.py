from .core import UserInput, FinalDevis

def calculate_pricing(user_input: UserInput) -> FinalDevis:
    finalDevis : FinalDevis = {}
    fixed_cost = float(user_input["fixed_cost"])
    cost_per_user = float(user_input["cost_per_user"])
    num_users = int(user_input["num_users"])
    target_margin = float(user_input["target_margin"])
    max_market_price = float(user_input["max_market_price"])

    finalDevis["cost_min_user"] = (fixed_cost / num_users) + cost_per_user
    finalDevis["price_theoretical"] = finalDevis["cost_min_user"] / (1 - target_margin)
    finalDevis["price_user"] = min(finalDevis["price_theoretical"], max_market_price)
    finalDevis["total_monthly"] = finalDevis["price_user"] * num_users
    return finalDevis
    
def calculate(user_input: UserInput) -> FinalDevis:
    finalDevis: FinalDevis = calculate_pricing(user_input)
    return finalDevis
    
    