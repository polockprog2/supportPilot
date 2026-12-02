#Pydantic's base class for defining data structures
#ChatMessage: Our custom data structure.
#message: str: The customer message must be text.
#min_length=1: Empty messages aren't allowed.
#max_length=2000: Messages cannot exceed 2,000 characters.

from pydantic import BaseModel, Field 

class chatMessage(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=2000,
        description="Customer's message to the support system",
    )