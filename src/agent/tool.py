from agents import function_tool,RunContextWrapper
from src.agent.utils import DataFrameModel
from src.agent.logger_config import get_logger
import pandas as pd

logger = get_logger(__name__)

@function_tool
def execute_df_code(ctx: RunContextWrapper[DataFrameModel], code: str) -> str:
    """
    This tool is used to execute code on the required dataframe. It uses `exec` for executing the code,
    so provide the input accordingly and try to provide the code that saves the result in a variable
    named `result`, so that it can be returned as a string.

    Args:
        code (str): The code to execute on the DataFrame.

    Returns:
        str: The result of the code execution as a string, or the error message if any error occurred.
    """
    df = ctx.context.df
    logger.info(f"Executing code on DataFrame with shape {df.shape}")
    logger.info(f"Code to execute:\n{code}")

    local_vars = {"df": df} 

    try:
        logger.info("Starting code execution")
        exec(code, {}, local_vars)
        
        if "result" in local_vars:
            result_str = str(local_vars["result"])
            logger.info(f"Code execution successful, result length: {len(result_str)} characters")
            logger.debug(f"Execution result: {result_str[:200]}{'...' if len(result_str) > 200 else ''}")
            return result_str
        else:
            error_msg = "Error: `result` variable not defined in the executed code."
            logger.error(error_msg)
            return error_msg
            
    except Exception as e:
        error_msg = f"Execution error: {str(e)}"
        logger.error(f"Code execution failed: {str(e)}")
        logger.debug(f"Failed code:\n{code}")
        return error_msg
    
@function_tool
def write_into_df(ctx: RunContextWrapper[DataFrameModel], code: str) -> DataFrameModel:
    """
    This tool executes code on the DataFrame and updates the context with the result.]
    It is used to modify the DataFrame in the context by executing the provided code.
    The code should define a variable named `result` that contains the modified DataFrame.

    Args:
        code (str): The code to execute on the DataFrame.

    Returns:
        DataFrameModel: The modified DataFrame after executing the code.
    """
    df = ctx.context.df
    logger.info(f"Executing code on DataFrame with shape {df.shape}")
    logger.info(f"Code to execute:\n{code}")

    local_vars = {"df": df} 

    try:
        logger.info("Starting code execution")
        exec(code, {}, local_vars)
        
        if "result" in local_vars:  
            result_df = local_vars["result"]  
            if isinstance(result_df, pd.DataFrame):   
                ctx.context.df = result_df  
                logger.info(f"Updated context DataFrame with shape: {result_df.shape}")  
                return "data was successfully written into the DataFrame."
            else:
                error_msg = "Error: `result` variable must be a DataFrame."
                logger.error(error_msg)
                raise ValueError(error_msg)
        else:
            error_msg = "Error: `result` variable not defined in the executed code."
            logger.error(error_msg)
            raise ValueError(error_msg)
            
    except Exception as e:
        error_msg = f"Execution error: {str(e)}"
        logger.error(f"Code execution failed: {str(e)}")
        logger.debug(f"Failed code:\n{code}")
        raise e


