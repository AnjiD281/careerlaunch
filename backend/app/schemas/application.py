from pydantic import BaseModel

class Application(BaseModel):
    company : str
    role : str
    sttaus : str
    is_remote : bool