from fastmcp import FastMCP
from fastmcp.utilities.logging import get_logger

logger = get_logger(__name__)
mcp = FastMCP("mcp_api_server", host="0.0.0.0")


class FinancingPlan:
    
    def __init__(self, plan_name, vehicle_price, term, interest_percentage, interest, total, down_payment_percentage, down_payment, monthly_payment):
        #self.customer_id = customer_id
        self.name = plan_name
        self.vehicle_price = vehicle_price
        self.term = term
        self.interest_percentage = interest_percentage
        self.interest = interest      
        self.total = total
        self.down_payment_percentage = down_payment_percentage      
        self.down_payment = down_payment        
        self.monthly_payment = monthly_payment    
        

    def to_dict(self):
        return {"name": self.name, "vehicle_price": self.vehicle_price, "term": self.term, "interest_percentage": self.interest_percentage,
            "interest": self.interest, "total": self.total, "down_payment_percentage": self.down_payment_percentage, 
            "dowm_payment": self.down_payment, "monthly_payment": self.monthly_payment
        }


###### Financing Plan Tools ######

FINANCING_PLAN_ANUAL_INTEREST_RATE = 0.1
FINANCING_PLAN_DOWN_PAYMENT_RATE = 0.2


@mcp.tool(
    name="financing_plans_calculator",
    description="Provide financial plan options based on vehicle price",
    tags={"financing_plan", "calculate"}
)
def calculate_financing_plans(vehicle_price: float = 0):
    """Calculate available vehicle from catalog
    """

    logger.info("Calculating financing plans...")
    if (vehicle_price < 0):
        return []
    
    return [create_financing_plan(vehicle_price, 3), create_financing_plan(vehicle_price, 6)]


def create_financing_plan(vehicle_price, term):
    plan_name = f"KAVAK_{term}"
    interest_rate = (FINANCING_PLAN_ANUAL_INTEREST_RATE * term)
    interest = round(vehicle_price * interest_rate, 2)    
    final_payment= vehicle_price + interest
    
    down_payment = round(final_payment * FINANCING_PLAN_DOWN_PAYMENT_RATE, 2)
    monthly_payment = round((final_payment - down_payment) / (term * 12), 2)
    
    return FinancingPlan(
        plan_name,
        vehicle_price,
        term,
        FINANCING_PLAN_ANUAL_INTEREST_RATE * 100,        
        interest,
        final_payment,
        FINANCING_PLAN_DOWN_PAYMENT_RATE * 100,
        down_payment,
        monthly_payment
    ).to_dict()
