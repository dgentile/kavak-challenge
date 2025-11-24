VEHICLE_JSON_DATA_ENRICHER_PROMPT="""Complete the following car specification in JSON format for the {vehicle}, released in Mexico:

"stock_id": {stock_id}
"make": "{vehicle_make}"
"model": "{vehicle_model}"
"version": "{vehicle_version}"
"year": {vehicle_year}
"body_type":
"engine":
"transmission": 
"drivetrain": 
"fuel_yype": 
"length": {length}
"width": {width}
"height": {height}
"infotainment_systems": -> List Equipment as bullets
"connectivity": 
    "bluetooth" : {bluetooth}
    "android_auto": -> true | fals
    "apple_car_play: {car_play}
"safety_equipment": -> List Equipment as bullets
"kilometers": {kms}
"price": {price}
"currency_type": "MXN"


# RULES
Do not include more properties

# FORMAT
Response in one line JSON format without ```json block 
"""