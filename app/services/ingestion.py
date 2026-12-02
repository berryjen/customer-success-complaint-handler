import SessionLocal from app.database
import Complaint, ComplaintStatus, ComplaintCreate from app.models

class ComplaintCreate(BaseModel):
    raw_content: str = Field(min_length=1)
    source: Literal["email","form", "webhook"]
    customer_email: str | None=None