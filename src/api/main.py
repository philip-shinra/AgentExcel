from fastapi import FastAPI,UploadFile,HTTPException,File
from src.agent.utils import load_all_sheets_as_dataframes_from_bytes
from src.agent.excel_agent import ExcelAgent
from src.agent.global_map import global_map
from src.agent.logger_config import get_logger

app = FastAPI(
    title="Excel Agent API",
    description="API for interacting with the Excel Agent application",
    version="1.0.0",
    openapi_tags=[
        {
            "name": "Excel Agent",
            "description": "Endpoints for managing and querying the Excel Agent"
        }
    ]
    )
logger = get_logger(__name__)

global_storage = {}

@app.get("/status")
def status():
    logger.info("Status endpoint called")
    return {"status": "running", "version": "1.0.0"}

@app.post("/upload_excel", tags=["Excel"])
async def upload_excel(file:UploadFile=File(...)):
    logger.info(f"Upload endpoint called with file: {file.filename}")
    if not file.filename.endswith((".xlsx", ".xls")):
        logger.warning("Invalid file type uploaded")
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an Excel file (.xlsx or .xls).")
    try:
        file_bytes = await file.read()
        sheets = load_all_sheets_as_dataframes_from_bytes(file_bytes)
        if not sheets:
            logger.warning("No sheets found in uploaded file")
            raise HTTPException(status_code=400, detail="No sheets found in the uploaded file.")
        global_storage["dfs"] = sheets
        logger.info(f"File processed successfully, {len(sheets)} sheets loaded")
        return {"message": "File processed successfully"}
    except Exception as e:
        logger.error(f"Failed to process the file: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to process the file: {str(e)}")

@app.get("/check_dataframes", tags=["Excel"])
async def check_dataframes():
    logger.info("Check dataframes endpoint called")
    if "dfs" not in global_storage or not global_storage["dfs"]:
        logger.warning("No dataframes available for check_dataframes")
        raise HTTPException(status_code=400, detail="No dataframes available. Please upload an Excel file first.")
    try:
        dfs = global_storage["dfs"]
        sheet_info = []
        for i, df in enumerate(dfs):
            sheet_info.append({
                "sheet_index": i,
                "shape": {"rows": int(df.shape[0]), "columns": int(df.shape[1])},
                "columns": df.columns.tolist()
            })
        df_preview = dfs[0].head().to_json(orient="records")
        logger.info(f"Returning info for {len(dfs)} sheets")
        return {
            "message": "Dataframes are available", 
            "total_sheets": len(dfs),
            "sheet_info": sheet_info,
            "dataframe_head": df_preview
        }
    except Exception as e:
        logger.error(f"Error checking dataframes: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error checking dataframes: {str(e)}")

@app.get("/check_running_response",tags=["Agent"])
async def check_running_response():
    logger.info("Check running response endpoint called")
    if "response_id" not in global_storage:
        logger.warning("No running response found")
        raise HTTPException(status_code=400, detail="No running response found.")
    return {"message": "Running response is available", "response": global_storage["response_id"]}

@app.get("/get_dataframe_context",tags=["Agent"])
async def get_dataframe_context():
    logger.info("Get dataframe context endpoint called")
    context_data = global_map.get("context_dataframe", None)
    if context_data is None:
        logger.warning("No context dataframe found")
        raise HTTPException(status_code=400, detail="No context dataframe found.")
    return context_data.to_json(orient="records")

@app.post("/start_chat",tags=["Agent"])
async def start_chat():
    logger.info("Start chat endpoint called")
    if "dfs" not in global_storage or not global_storage["dfs"]:
        logger.warning("No dataframes available for chat")
        raise HTTPException(status_code=400, detail="No dataframes available. Please upload an Excel file first.")
    if len(global_storage["dfs"]) < 2:
        logger.warning("Insufficient dataframes for chat")
        raise HTTPException(status_code=400, detail="Insufficient dataframes. Expected at least 2 sheets (data and rules).")
    try:
        agent_obj = ExcelAgent(
            data_dataframe=global_storage["dfs"][2],
            rules_dataframe=global_storage["dfs"][1],
        )
        global_storage["agent_obj"] = agent_obj
        logger.info("Chat started successfully")
        return {"message": "Chat started successfully"}
    except Exception as e:
        logger.error(f"Failed to initialize agent: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to initialize agent: {str(e)}")

@app.post("/run_query", tags=["Agent"])
async def run_query(query: str):
    logger.info(f"Run query endpoint called with query: {query}")
    response_id = global_storage.get("response_id", None)
    agent_obj = global_storage.get("agent_obj", None)
    if not agent_obj:
        logger.warning("Agent object not found for run_query")
        raise HTTPException(status_code=400, detail="Agent object not found. Please start a chat first.")
    result = await agent_obj._run_single_instance(query=query, response_id=response_id)
    global_storage["response_id"] = result.last_response_id
    final_response = result.final_output
    logger.info("Query executed successfully")
    return {
        "message": "Query executed successfully",
        "result": final_response.final_result,
        "reasoning": final_response.reasoning,
        "code": final_response.code
    }






