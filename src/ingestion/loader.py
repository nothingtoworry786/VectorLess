import json 
from typing import List,Dict

def Load_documents(file_path:str)->List[Dict]:
    try:
        with open(file_path,'r')as f:
            data=json.load(f);
        return data;
    except Exception as e:
        print(f"Error loading documents: {e}")
        return []
    except json.JSONDecodeError:
        print("Error decoding JSON. Please check the file format.")
        return []
    