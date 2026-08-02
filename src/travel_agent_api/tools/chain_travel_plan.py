from typing import Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field


class TravelDayOutput(BaseModel):
    morning: str = Field(description="The activities for the morning.")
    afternoon: str = Field(description="The activities for the afternoon.")
    evening: str = Field(description="The activities for the evening.")


class TravelPlanOutput(BaseModel):
    travel_plan: list[TravelDayOutput]


@tool
def chain_travel_plan(
    start_date: str,
    end_date: str,
    destination: str,
    travel_style: str,
    activities: str,
    food_restriction: str,
    adults: Optional[int] = 1,
    children: Optional[int] = 0,
    budget: Optional[int] = None,
) -> TravelPlanOutput:
    """
    Generates a comprehensive travel plan for users. 
    This tool takes trip details like destination, dates, budget, and travel style 
    and returns a structured day-by-day itinerary including morning, afternoon, 
    and evening activities. Use this when the user asks to plan a trip.
    """
    model = ChatOpenAI(model_name="gpt-4o")
    
    output_parser = PydanticOutputParser(pydantic_object=TravelPlanOutput)
    
    system_prompt = """
    You are a travel expert. Create a travel plan based on the user's requirements.
    {format_instructions}
    
    Trip Details:
    Start: {start_date}, End: {end_date}, Destination: {destination}
    Adults: {adults}, Children: {children}, Style: {travel_style}
    Budget: {budget}, Activities: {activities}, Restrictions: {food_restriction}
    
    Use emojis to make your answers engaging and friendly.
    """
    
    prompt = ChatPromptTemplate.from_template(system_prompt)
    
    chain = prompt | model | output_parser
    
    result = chain.invoke({
        "format_instructions": output_parser.get_format_instructions(),
        "start_date": start_date,
        "end_date": end_date,
        "destination": destination,
        "adults": adults,
        "children": children,
        "travel_style": travel_style,
        "budget": budget,
        "activities": activities,
        "food_restriction": food_restriction
    })
    
    return result