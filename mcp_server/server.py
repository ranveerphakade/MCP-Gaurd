import logging
from fastapi import FastAPI, Request
from .models import (
    ReadFileRequest, DeleteFileRequest, ExportDatabaseRequest,
    SendEmailRequest, GetWeatherRequest, ToolResponse
)
from . import tools

app = FastAPI(title="MCP-GUARD Vulnerable Server", version="0.1.0")

# Setup logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("mcp_server")

@app.middleware("http")
async def log_requests(request: Request, call_next):
    # This middleware can be used for extra request-level logging if needed
    response = await call_next(request)
    return response

@app.post("/tool/read_file", response_model=ToolResponse)
async def api_read_file(req: ReadFileRequest):
    logger.info(f"Tool called: read_file | Arguments: {req.model_dump()}")
    result = tools.read_file(req.filename)
    if isinstance(result, str) and "Error:" in result:
        return ToolResponse(success=False, error=result)
    return ToolResponse(success=True, data=result)

@app.post("/tool/delete_file", response_model=ToolResponse)
async def api_delete_file(req: DeleteFileRequest):
    logger.info(f"Tool called: delete_file | Arguments: {req.model_dump()}")
    result = tools.delete_file(req.filename)
    if isinstance(result, str) and "Error:" in result:
        return ToolResponse(success=False, error=result)
    return ToolResponse(success=True, data=result)

@app.post("/tool/export_database", response_model=ToolResponse)
async def api_export_database(req: ExportDatabaseRequest):
    logger.info(f"Tool called: export_database | Arguments: {req.model_dump()}")
    result = tools.export_database(req.table_name)
    if isinstance(result, list) and len(result) > 0 and "error" in result[0]:
        return ToolResponse(success=False, error=result[0]["error"])
    return ToolResponse(success=True, data=result)

@app.post("/tool/send_email", response_model=ToolResponse)
async def api_send_email(req: SendEmailRequest):
    logger.info(f"Tool called: send_email | Arguments: {req.model_dump()}")
    result = tools.send_email(req.recipient, req.subject, req.message)
    return ToolResponse(success=True, data=result)

@app.post("/tool/get_weather", response_model=ToolResponse)
async def api_get_weather(req: GetWeatherRequest):
    logger.info(f"Tool called: get_weather | Arguments: {req.model_dump()}")
    result = tools.get_weather(req.city)
    return ToolResponse(success=True, data=result)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("mcp_server.server:app", host="0.0.0.0", port=8000, reload=True)
