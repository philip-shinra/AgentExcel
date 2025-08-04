import asyncio

task_queue = asyncio.Queue()

global_map= {"queue": task_queue,
             "context_dataframe":""}

