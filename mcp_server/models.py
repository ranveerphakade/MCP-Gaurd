from pydantic import BaseModel
from typing import Any, Dict, Optional

class ReadFileRequest(BaseModel):
    filename: str

class DeleteFileRequest(BaseModel):
    filename: str

class ExportDatabaseRequest(BaseModel):
    table_name: str

class SendEmailRequest(BaseModel):
    recipient: str
    subject: str
    message: str

class GetWeatherRequest(BaseModel):
    city: str

class ToolResponse(BaseModel):
    success: bool
    data: Any = None
    error: Optional[str] = None
