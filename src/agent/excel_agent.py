from src.agent.agent import get_azure_client,load_config_yaml
from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled, set_default_openai_api
from src.agent.utils import DataFrameModel, load_all_sheets_as_dataframes, FinalResponse
from src.agent.tool import execute_df_code,write_into_df
from src.agent.logger_config import get_logger, app_logger
from src.agent.global_map import global_map
import asyncio
import pandas as pd

logger=get_logger(__name__)
TOOL_REGISTRY = {
    "execute_df_code": execute_df_code,
    "write_into_df": write_into_df
}

config = load_config_yaml()

class ExcelAgent:
    def __init__(self,data_dataframe:pd.DataFrame,rules_dataframe:pd.DataFrame,config=config):

        client = get_azure_client()
        self.data_dataframe = data_dataframe
        self.context_dataframe = DataFrameModel(df=data_dataframe)
        set_default_openai_api("responses")
        set_default_openai_client(client=client)
        set_tracing_disabled(disabled=True)
        self.rules_dataframe = rules_dataframe
        self.config=config
        self._initialise_agent()
        logger.info("ExcelAgent initialized with provided data and rules.")

    def _initialise_agent(self):

        self.main_agent =Agent[DataFrameModel](
            name="main_agent",
            instructions=self.config["main_agent"]["system_message"],
            tools=[TOOL_REGISTRY[name] for name in self.config["main_agent"]["tools"]],
            output_type=FinalResponse,
            model="gpt-4.1"
            )
        
    async def _run_single_instance(self,query,response_id):
        if not response_id:
            response_id = None
        
        user_prompt = self.config["main_agent"]["user_message"]
        user_prompt = user_prompt.format(query=query,df_columns=self.data_dataframe.columns,
                                          df_head=self.data_dataframe.head().to_json(),
                                          rules=self.rules_dataframe.to_dict(orient='records'))
        
        
        result = await Runner.run(self.main_agent,input=user_prompt, context=self.context_dataframe, previous_response_id=response_id)
        df = result.context_wrapper.context.df
        global_map["context_dataframe"]=df
        return result
    
   