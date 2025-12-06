from pydantic import BaseModel

class EvidenceModel(BaseModel):
    file_id: str
    file_path: str
    file_hash: str
    uploader: str
