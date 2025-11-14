import logging
import sys
import os
import traceback
import json
from datetime import datetime
class Logger:
    def __init__(self, log_file='backend.log'):
        self.log_file = log_file
        # Local logging only; remote logging disabled

        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )
        self.logger = logging.getLogger('ML_Pipeline')

    def info(self, message, details=None):
        self.logger.info(message)

    def warning(self, message, details=None):
        self.logger.warning(message)

    def error(self, message, exception=None, details=None):
        self.logger.error(message)
        stack_trace = None

        if exception:
            stack_trace = ''.join(traceback.format_exception(
                type(exception), exception, exception.__traceback__
            ))
            self.logger.error(f"Exception: {stack_trace}")

        if details is None:
            details = {}

        if exception:
            details['exception_type'] = type(exception).__name__
            details['exception_message'] = str(exception)

    def critical(self, message, exception=None, details=None):
        self.logger.critical(message)
        stack_trace = None

        if exception:
            stack_trace = ''.join(traceback.format_exception(
                type(exception), exception, exception.__traceback__
            ))
            self.logger.critical(f"Exception: {stack_trace}")

        if details is None:
            details = {}

        if exception:
            details['exception_type'] = type(exception).__name__
            details['exception_message'] = str(exception)

    def log_experiment(self, experiment_data):
        # Remote experiment logging disabled; keep method for API compatibility
        self.info(
            "Experiment run (remote logging disabled)",
            {
                'dataset_id': experiment_data.get('dataset_id'),
                'model_id': experiment_data.get('model_id'),
            },
        )
        return None

global_logger = Logger()
