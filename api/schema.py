from pydantic import BaseModel, Field


class Customer(BaseModel):
    Gender: str
    Senior_Citizen: str = Field(alias="Senior Citizen") 
    Partner: str
    Dependents: str
    Tenure_Months: int = Field(alias="Tenure Months")
    Phone_Service: str = Field(alias="Phone Service")
    Multiple_Lines: str = Field(alias="Multiple Lines")
    Internet_Service: str = Field(alias="Internet Service")
    Online_Security: str = Field(alias="Online Security")
    Online_Backup: str = Field(alias="Online Backup")
    Device_Protection: str = Field(alias="Device Protection")
    Tech_Support: str = Field(alias="Tech Support")
    Streaming_TV: str = Field(alias="Streaming TV")
    Streaming_Movies: str = Field(alias="Streaming Movies")
    Contract: str
    Paperless_Billing: str = Field(alias="Paperless Billing")
    Payment_Method: str = Field(alias="Payment Method")
    Monthly_Charges: float = Field(alias="Monthly Charges")
    Total_Charges: float = Field(alias="Total Charges")
    CLTV: float