import asyncio
import csv
import os

from langchain_core.document_loaders import BaseLoader
from langchain_core.prompts import PromptTemplate

from langchain_openai import ChatOpenAI
from kavak.catalog_rag_tool.prompts import VEHICLE_JSON_DATA_ENRICHER_PROMPT


class CSVCatalogRowTransformer():
    def __init__(self, prompt_template: str):
        self.prompt_template = prompt_template        
        self.prompt = PromptTemplate(
            input_variables=["vehicle", "vehicle_make", "vehicle_model", "vehicle_version", "vehicle_year",
                    "length","width","height", "bluetooth","car_play", "kms", "price", "stock_id"
                ],
            template=self.prompt_template
        )
        self.llm = ChatOpenAI(
            api_key= os.getenv("OPENAI_API_KEY"),
            model = "gpt-4o-mini-2024-07-18", 
            temperature = 0.1
        )

    async def transform(self, row):                
        vehicle = f"{row["make"]} {row["model"]} {row["version"]}, year {row["year"]}"

        chain = self.prompt | self.llm

        response = await chain.ainvoke({
            "vehicle": vehicle,
            "vehicle_make": row["make"],
            "vehicle_model": row["model"],
            "vehicle_version": row["version"],
            "vehicle_year": row["year"],
            "length": row["length"],
            "width": row["width"],
            "height": row["height"],
            "bluetooth": True if row["bluetooth"]=="Y" else False,
            "car_play": True if row["car_play"]=="Y" else False,
            "kms": row["kms"],
            "price": row["price"],
            "stock_id": row["stock_id"]
        })

        return response.content



class CatalogCSVLoader(BaseLoader):
    def __init__(self, file_path: str):
        self.file_path = file_path


    async def write_documents(self, output_directory, row_transformer, extension: str):
        docs = []
        with open(self.file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                document = await row_transformer.transform(row)
                document_name = f"{row["stock_id"]}__{row["make"]}__{row["model"]}__{row["version"]}__{row["year"]}"
                document_name = document_name.replace(" ","_")
                file_name = f"{output_directory}{os.sep}{document_name}.{extension}"
                with open(file_name, 'w') as file:
                    # Write the string to the file
                    file.write(document)

        return
    

    async def write_json_file(self, output_directory, row_transformer, extension: str):
        json_list = []
        with open(self.file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for i, row in enumerate(reader):
                json_list.append( await row_transformer.transform(row) )

        file_name = f"{output_directory}{os.sep}data_dump.{extension}"
        with open(file_name, 'w') as file:
            file.write("[\n")
            for j in json_list:
                file.write("  ")
                file.write(j)
                file.write(",\n")
            file.write("]")
        return


loader = CatalogCSVLoader("./data/csv/catalog.csv")

asyncio.run(loader.write_json_file("./data/json", CSVCatalogRowTransformer(VEHICLE_JSON_DATA_ENRICHER_PROMPT), "json"))

