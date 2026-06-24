import os
from typing import Optional
from dotenv import load_dotenv
from langchain_core.tools import tool
from pydantic import BaseModel, Field
import serpapi


load_dotenv()


class FlightsInput(BaseModel):
    departure_airport: str = Field(
        description="The departure airport code (IATA)."
    )
    arrival_airport: str = Field(description="The arrival airport code (IATA).")
    outbound_date: str = Field(
        description="The outbound date (YYYY-MM-DD) e.g. 2024-12-13."
    )
    return_date: str = Field(
        description="The return date (YYYY-MM-DD) e.g. 2024-12-19."
    )
    adults: Optional[int] = Field(
        1, description="The number of adults. Defaults to 1."
    )
    children: Optional[int] = Field(
        0, description="The number of children. Defaults to 0."
    )


class FlightsInputSchema(BaseModel):
    params: FlightsInput


@tool(args_schema=FlightsInputSchema)
def flights_finder(params: FlightsInput):
    """Tool per la ricerca di voli tramite l'engine Google Flights di SerpApi."""
    try:
       
        api_params = {
            "engine": "google_flights",
            "hl": "it",
            "gl": "it",
            "currency": "EUR",
            "stops": "1",
            "departure_id": params.departure_airport,
            "arrival_id": params.arrival_airport,
            "outbound_date": params.outbound_date,
            "return_date": params.return_date,
            "adults": params.adults,
            "children": params.children,
        }

        
        client = serpapi.Client(api_key=os.getenv("SERPAPI_API_KEY"))

        
        results = client.search(api_params)
        return results

    except Exception as e:
        return f"Errore durante la chiamata API: {str(e)}"