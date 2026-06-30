import re

class Tokenizer():
    def __init__(self):
        pass
    
    def parse(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as f:
            raw_text: str = f.read()
        
        result: list = re.split(r'([,.:;?!_"()\']|--|\s)', raw_text)
        result = [item for item in result if item.strip()]
        return result

    
        
        
        

    