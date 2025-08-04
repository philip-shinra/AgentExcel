"""
Centralized logging configuration for the Excel Agent application.

This module provides a unified logging setup that should be imported
by all other modules in the application.
"""

import logging
import os
from pathlib import Path

def setup_logging(log_level: str = "INFO", log_file: str = None):
    """
    Configure centralized logging for the entire application.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional log file path. If None, uses default 'excel_agent.log'
    """
    if log_file is None:
        
        log_dir = Path(__file__).parent.parent.parent / "logs"
        log_dir.mkdir(exist_ok=True)
        log_file = log_dir / "excel_agent.log"
    
    
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler()
        ],
        force=True  
    )
    
  
    logging.getLogger('urllib3').setLevel(logging.WARNING)
    logging.getLogger('requests').setLevel(logging.WARNING)
    logging.getLogger('openai').setLevel(logging.WARNING)
    logging.getLogger('httpx').setLevel(logging.WARNING)
    
    # Create application logger
    app_logger = logging.getLogger('excel_agent')
    app_logger.info(f"Logging initialized - Level: {log_level}, File: {log_file}")
    
    return app_logger

def get_logger(module_name: str):
    """
    Get a logger for a specific module.
    
    Args:
        module_name: Name of the module (usually __name__)
        
    Returns:
        Logger instance for the module
    """
    return logging.getLogger(f'excel_agent.{module_name}')

_app_logger = setup_logging()

app_logger = _app_logger
