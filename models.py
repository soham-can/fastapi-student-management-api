from pydantic import BaseModel,Field

class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50, description="The name of the student")
    age: int = Field(gt=1, lt=30, description="The age of the student")
    department: str
    email: str 
    cgpa: float = Field(gt=0.0, lt=10.0, description="The CGPA of the student")

class StudentUpdate(BaseModel):
    name: str | None = Field(default = None, min_length=2, max_length=50)
    age: int | None = Field(default = None, gt=1, lt=30 )
    department: str | None = None
    email: str | None = None
    cgpa: float | None = Field(default = None, ge=0.0, le=10.0)

class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    department: str
    email: str
    cgpa: float
    phone_number: str | None = None

    model_config = {"from_attributes": True}
