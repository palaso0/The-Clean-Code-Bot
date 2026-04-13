import re

class SecurityScanner:
    @staticmethod
    def sanitize_code(code: str) -> str:
        """
        Prevents prompt injection by removing common escape sequences 
        and limiting specialized tokens.
        """
        # Remove markdown code block delimiters if they exist in the input to avoid tricking the parser
        sanitized = code.replace("```", "'''")
        
        # Remove potential XML-like tags that correspond to our output format
        sanitized = re.sub(r'</?analysis>', '', sanitized, flags=re.IGNORECASE)
        sanitized = re.sub(r'</?refactored_code>', '', sanitized, flags=re.IGNORECASE)
        
        return sanitized.strip()

    @staticmethod
    def validate_input(code: str, max_length: int = 5000) -> bool:
        """
        Validates minimum and maximum length to prevent token abuse.
        """
        if not code or len(code) < 10:
            return False
        if len(code) > max_length:
            return False
        return True
