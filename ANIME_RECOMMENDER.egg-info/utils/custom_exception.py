"""
Custom exception handling module for the ANIME-RECOMMENDER project.
This module provides enhanced exception classes with detailed error information
including file name, line number, and error details for better debugging.
"""

import sys


class CustomException(Exception):
    """
    Custom exception class that provides detailed error information.
    
    This class extends the base Exception class to include:
    - Custom error message
    - Original exception details
    - File name where the error occurred
    - Line number where the error occurred
    
    Attributes:
        error_message (str): Formatted error message with all error details
    """
    
    def __init__(self, message: str, error_detail: Exception = None):
        """
        Initialize the custom exception with a message and optional error details.
        
        Args:
            message (str): User-friendly error message describing what went wrong
            error_detail (Exception, optional): The original exception that caused this error
        """
        # Generate detailed error message with file and line information
        self.error_message = self.get_detailed_error_message(message, error_detail)
        # Call parent class constructor with the detailed error message
        super().__init__(self.error_message)

    @staticmethod
    def get_detailed_error_message(message, error_detail):
        """
        Generate a detailed error message with file and line number information.
        
        This static method extracts traceback information to provide context about
        where the error occurred in the code.
        
        Args:
            message (str): User-friendly error message
            error_detail (Exception, optional): The original exception object
            
        Returns:
            str: Formatted error message containing:
                - Original message
                - Error details (if provided)
                - File name where error occurred
                - Line number where error occurred
        """
        # Extract traceback information from the current exception context
        # exc_tb contains the traceback object with file and line information
        _, _, exc_tb = sys.exc_info()
        
        # Get the filename from the traceback frame, or "Unknown File" if not available
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown File"
        
        # Get the line number from the traceback, or "Unknown Line" if not available
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown Line"
        
        # Format and return the detailed error message
        return f"{message} | Error: {error_detail} | File: {file_name} | Line: {line_number}"

    def __str__(self):
        """
        Return the string representation of the exception.
        
        Returns:
            str: The detailed error message
        """
        return self.error_message