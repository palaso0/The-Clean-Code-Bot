import os
from groq import Groq
from .prompts import SYSTEM_PROMPT, REFACTOR_TEMPLATE
from .security import SecurityScanner

class CodeRefactorer:
    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)
        self.scanner = SecurityScanner()

    def refactor(self, code: str):
        if not self.scanner.validate_input(code):
            raise ValueError("Invalid input: Code is too short or exceeds limits.")

        sanitized_code = self.scanner.sanitize_code(code)
        
        prompt = REFACTOR_TEMPLATE.format(code=sanitized_code)

        completion = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2, # Lower temperature for better code generation consistency
            max_tokens=4096,
        )

        response = completion.choices[0].message.content
        return self._parse_response(response)

    def _parse_response(self, response: str):
        import re
        
        analysis = ""
        analysis_match = re.search(r'<analysis>(.*?)</analysis>', response, re.DOTALL)
        if analysis_match:
            analysis = analysis_match.group(1).strip()

        refactored = ""
        code_match = re.search(r'<refactored_code>(.*?)</refactored_code>', response, re.DOTALL)
        if code_match:
            refactored = code_match.group(1).strip()
            # Clean up potential markdown code blocks inside the tag
            refactored = re.sub(r'^```\w*\n', '', refactored)
            refactored = re.sub(r'\n```$', '', refactored)
        
        return analysis, refactored
