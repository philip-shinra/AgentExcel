from agents import Agent, Runner , set_default_openai_client,set_tracing_disabled,set_default_openai_api
from openai import AsyncAzureOpenAI
import os 
import logging
from dotenv import load_dotenv
from src.agent.utils import DataFrameModel,load_all_sheets_as_dataframes,FinalResponse
import asyncio
from src.agent.tool import execute_df_code
import yaml
from src.agent.logger_config import get_logger, app_logger

# Get logger for this module
logger = get_logger(__name__)

# Load .env file from the root directory (two levels up from current file)
env_path = os.path.join(os.path.dirname(__file__), "..", "..", ".env")
load_dotenv(env_path)

TOOL_REGISTRY = {
    "execute_df_code": execute_df_code
}

AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_KEY=os.getenv("AZURE_OPENAI_KEY")
AZURE_SERVICES_ENDPOINT = os.getenv("AZURE_SERVICES_ENDPOINT")
AZURE_SERVICES_KEY = os.getenv("AZURE_SERVICES_KEY")

logger.info(f"Azure endpoint configured: {AZURE_SERVICES_ENDPOINT}")
logger.info("Azure OpenAI client initialization starting")


def get_azure_client():

    client = AsyncAzureOpenAI(
        azure_endpoint=AZURE_SERVICES_ENDPOINT,
        azure_deployment="gpt-4.1",
        api_key=AZURE_SERVICES_KEY,
        api_version="2025-03-01-preview"
    )
    return client


logger.info("Azure OpenAI client configured successfully")

def load_config_yaml():
    config_path = os.path.join(os.path.dirname(__file__), "agent_config.yaml")
    logger.info(f"Loading configuration from: {config_path}")
    try:
        with open(config_path) as f:
            config = yaml.safe_load(f)
        logger.info("Configuration loaded successfully")
        return config
    except FileNotFoundError:
        logger.error(f"Configuration file not found: {config_path}")
        raise
    except yaml.YAMLError as e:
        logger.error(f"Error parsing YAML configuration: {e}")
        raise


# config = load_config_yaml()
# logger.info("Initializing main agent")
# main_agent = Agent[DataFrameModel](
#     name="main_agent",
#     instructions=config["main_agent"]["system_message"],
#     tools=[TOOL_REGISTRY[name] for name in config["main_agent"]["tools"]],
#     output_type=FinalResponse,
#     model="gpt-4.1"
# )
# logger.info("Main agent initialized successfully")


# def run_agent(dfs):
#     """
#     Function to run the main agent.
#     """
#     logger.info("Starting agent execution")
#     data_df=dfs[2]
#     rules_df = dfs[1]
#     df_columns=data_df.columns
#     df_head = data_df.head().to_json()
#     context_df =DataFrameModel(df=data_df)
    

#     rules = rules_df.to_dict(orient='records')

#     user_query = input("Enter your query: ")
#     logger.info(f"User query received: {user_query}")
    
#     user_prompt = config["main_agent"]["user_message"]
#     user_prompt = user_prompt.format(query=user_query,df_columns=df_columns,df_head=df_head,rules=rules)
#     logger.debug(f"Formatted user prompt: {user_prompt}")
    
#     logger.info("Running agent with user prompt")
#     result = asyncio.run(Runner.run(main_agent,input=user_prompt,context=context_df))
#     logger.info("Agent execution completed")
#     logger.info(f"Agent result: {result}")
    


# file_path = r"C:\Users\HGF1KOR\Documents\EXCEL\excel\data\medical_representative_sales_data.xlsx"

# logger.info("EXCEL AGENT APPLICATION STARTING")
# logger.info(f"Loading dataframes from: {file_path}")
# dataframes = load_all_sheets_as_dataframes(file_path=file_path)
# logger.info(f"Successfully loaded {len(dataframes)} dataframes")
# logger.info("Starting agent execution")
# run_agent(dataframes)


