from pydantic import BaseModel


"""
 Body:{ "text": string, "offset": int, "mode": "encrypt"/”decrypt”  }
"""


class CeasarBody(BaseModel):
    text: str
    offset: int
    mode: str


class FenceBody(BaseModel):
    text: str
