"""Logging configuration for ETL pipeline."""

import logging
import sys
from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from src.config.settings import settings


def setup_logging():
    """Setup logging configuration with Unicode support."""
    try:
        # Try with encoding parameter (Python 3.7+)
        logging.basicConfig(
            level=getattr(logging, settings.log_level.upper()),
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(settings.log_file, encoding='utf-8'),
                logging.StreamHandler(sys.stdout, encoding='utf-8')
            ]
        )
    except TypeError:
        # Fallback for older Python versions
        logging.basicConfig(
            level=getattr(logging, settings.log_level.upper()),
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(settings.log_file, encoding='utf-8'),
                logging.StreamHandler(sys.stdout)
            ]
        )
    
    return logging.getLogger(__name__)


def safe_log(logger, level: str, message: str):
    """Log message with Unicode safety fallback."""
    try:
        if level == 'info':
            logger.info(message)
        elif level == 'warning':
            logger.warning(message)
        elif level == 'error':
            logger.error(message)
        elif level == 'debug':
            logger.debug(message)
    except UnicodeEncodeError:
        # Fallback: replace emojis with text equivalents
        fallback_message = message.replace('📊', '[STATS]').replace('🔄', '[UPDATE]').replace('✓', '[OK]').replace('❌', '[ERROR]').replace('⚠️', '[WARN]').replace('⏭️', '[SKIP]').replace('🗺️', '[MAP]').replace('🌐', '[WEB]').replace('📋', '[INFO]').replace('🕐', '[TIME]').replace('📥', '[EXTRACT]').replace('🔄', '[TRANSFORM]').replace('📤', '[LOAD]').replace('🎉', '[SUCCESS]').replace('🔥', '[FIRE]').replace('📅', '[DATE]').replace('⏱️', '[DURATION]').replace('🚀', '[START]').replace('🔍', '[SEARCH]').replace('📝', '[CREATE]')
        if level == 'info':
            logger.info(fallback_message)
        elif level == 'warning':
            logger.warning(fallback_message)
        elif level == 'error':
            logger.error(fallback_message)
        elif level == 'debug':
            logger.debug(fallback_message) 