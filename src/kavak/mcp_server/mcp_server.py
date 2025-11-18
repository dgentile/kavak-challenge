import sqlite3

from langchain_community.document_loaders import WebBaseLoader

from fastmcp import FastMCP
from fastmcp.utilities.logging import get_logger

logger = get_logger(__name__)
mcp = FastMCP("mcp_api_server", host="0.0.0.0")

db = sqlite3.connect(":memory:")
dump_file = "./catalog_dump.sql"
with open(dump_file, 'r') as file:
    dump = file.read()
cursor = db.cursor()
cursor.executescript(dump)
db.commit()

#### Row Factories ####
# Assuming the order of columns in the SELECT statement matches the
# order of arguments in the User class's __init__ method.
def vehicle_row_factory(cursor, row):
    return Vehicle(*row).to_dict()

def financing_plan_row_factory(cursor, row):
    return FinancingPlan(*row).to_dict()

########### Domain ###############
class Vehicle:
    def __init__(self, stock_id, kilometers, price, brand, model, year, version,
        bluetooth, length, width, height, car_play):
        self.stock_id = stock_id
        self.kilometers = kilometers
        self.price = price
        self.brand = brand
        self.model = model
        self.year = year
        self.version = version
        self.bluetooth = bluetooth
        self.length = length
        self.width = width
        self.height = height
        self.car_play = car_play

    def to_dict(self):
        return {"stock_id": self.stock_id, "kilometers": self.kilometers, "price": self.price, "brand": self.brand,
            "model": self.model, "year": self.year, "version": self.version, "bluetooth": self.bluetooth, 
            "length": self.length, "width": self.width, "height": self.height, "car_play": self.car_play
        }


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

########### Tools ###############

###### Vehicles Tools ######
@mcp.tool(
    name="search_brands",
    description="Search brands with optional min_price, max_price and brand filtering.",
    tags={"brands", "search"}
)
async def get_brands(min_price: float = 0, max_price: float = 0, brand: str = ""):
    """Returns available vehicle's brands in catalog
    """

    logger.info("Getting brands...")
    query = "SELECT DISTINCT brand FROM vehicles where 1=1"
    if min_price > 0:
        query += " and price >= :min_price"
    
    if max_price > 0:
        query += " and price <= :max_price"
    
    if brand:
        query += " and brand = :brand COLLATE NOCASE;"

    db.row_factory = None
    cursor = db.cursor()
    cursor.execute(query, 
        {"min_price": min_price, "max_price":max_price, "brand":brand})
    rows = cursor.fetchall()
    brands = [{"brand" : v[0]} for v in rows]
    
    return brands


@mcp.tool(
    name="search_vehicles",
    description="Search vehicles with optional min_price, max_price and brand filtering.",
    tags={"vehicles", "search"}
)
async def search_vehicles(min_price: float = 0, max_price: float = 0, brand: str = ""):
    """Returns available vehicle from catalog
    """

    logger.info("Getting vehicles...")
    query = "SELECT stock_id, kilometers, price, brand, model, year, version, bluetooth, length, width, height, car_play FROM vehicles where 1=1"
    if min_price > 0:
        query += " and price >= :min_price"
    
    if max_price > 0:
        query += " and price <= :max_price"
    
    if brand:
        query += " and brand = :brand COLLATE NOCASE;"

    db.row_factory = vehicle_row_factory
    cursor = db.cursor()
    cursor.execute(query, 
        {"min_price": min_price, "max_price":max_price, "brand":brand})
    vehicles = cursor.fetchall()
    
    return vehicles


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



########### KAVAK INFORMATION ###########
@mcp.tool(
    name="kavak",
    description="Returns information about Kavak's value proposition",
    tags={"kavak", "info"}
)
def get_kavak_info():
    """Returns information about Kavak's value proposition
    """

    logger.info("Getting info about Kavak...")
    loader = WebBaseLoader("https://www.kavak.com/mx/blog/sedes-de-kavak-en-mexico")
    return loader.load()
