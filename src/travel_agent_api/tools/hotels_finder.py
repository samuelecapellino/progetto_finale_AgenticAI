import os
from enum import IntEnum
from typing import Optional
from dotenv import load_dotenv
from langchain_core.tools import tool
from pydantic import BaseModel, Field
import serpapi

load_dotenv()


class HotelClassEnum(IntEnum):
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5


class HotelsInput(BaseModel):
    q: str = Field(description="Location of the hotel.")
    check_in_date: str = Field(
        description="The outbound date (YYYY-MM-DD) e.g. 2024-12-13."
    )
    check_out_date: str = Field(
        description="The return date (YYYY-MM-DD) e.g. 2024-12-19."
    )
    adults: Optional[int] = Field(1, description="The number of adults. Defaults to 1.")
    children: Optional[int] = Field(
        0, description="The number of children. Defaults to 0."
    )
    hotel_class: Optional[int] = Field(
        2, description="The hotel class available from 2 to 5. Defaults to 2."
    )


class HoltesInputSchema(BaseModel):
    params: HotelsInput


@tool(args_schema=HoltesInputSchema)
def hotels_finder(params: HotelsInput):
    """
    (Documentazione invariata...)
    """
    try:
       
        api_params = {
            "engine": "google_hotels",
            "hl": "it",
            "gl": "it",
            "currency": "EUR",
            "q": params.q,
            "check_in_date": params.check_in_date,
            "check_out_date": params.check_out_date,
            "adults": params.adults,
            "children": params.children,
            "hotel_class": params.hotel_class,
            "num": 5,
        }

        
        client = serpapi.Client(api_key=os.getenv("SERPAPI_API_KEY"))

        
        results = client.search(api_params)
        
        
        properties = results.get("properties", [])
        
        print("*" * 80)
        print("hotels_finder - Success")
        print("*" * 80)
        
        return properties

    except Exception as e:
        print("Error:", e)
        return f"Errore durante la chiamata all'API Hotel: {str(e)}"