from typing import Optional
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field


class TravelPlanInput(BaseModel):
    start_date: str = Field(
        description="The start date of the trip (YYYY-MM-DD) e.g. 2024-12-13."
    )
    end_date: str = Field(
        description="The end date of the trip (YYYY-MM-DD) e.g. 2024-12-19."
    )
    destination: str = Field(description="The destination of the trip.")
    adults: Optional[int] = Field(1, description="The number of adults. Defaults to 1.")
    children: Optional[int] = Field(
        0, description="The number of children. Defaults to 0."
    )
    travel_style: str = Field(
        description="The style of travel. e.g. adventure, relax, culture, backpacking, luxury, family-friendly."
    )
    budget: Optional[int] = Field(description="The total budget for the trip.")
    activities: str = Field(
        description="The preferred activities. e.g. culture, nature, food, shopping."
    )
    food_restriction: str = Field(
        description="Any food restrictions. e.g. vegetarian, gluten-free."
    )


class TravelPlanInputSchema(BaseModel):
    pass


class TravelDayOutput(BaseModel):
    morning: str = Field(description="The activities for the morning.")
    afternoon: str = Field(description="The activities for the afternoon.")
    evening: str = Field(description="The activities for the evening.")


class TravelPlanOutput(BaseModel):
    travel_plan: list[TravelDayOutput]


@tool(args_schema=TravelPlanInput) # Modificato: deve essere TravelPlanInput, non TravelPlanInputSchema vuoto
def chain_travel_plan(params: TravelPlanInput) -> TravelPlanOutput:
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
        "start_date": params.start_date,
        "end_date": params.end_date,
        "destination": params.destination,
        "adults": params.adults,
        "children": params.children,
        "travel_style": params.travel_style,
        "budget": params.budget,
        "activities": params.activities,
        "food_restriction": params.food_restriction
    })
    
    return result