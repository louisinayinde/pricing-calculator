from typing import TypedDict


class UserInput(TypedDict):
    fixed_cost: str
    cost_per_user: str
    num_users: str
    target_margin: str
    max_market_price: str
    
class FinalDevis(TypedDict):
    cost_min_user: float
    price_theoretical: float
    price_user: float
    total_monthly: float