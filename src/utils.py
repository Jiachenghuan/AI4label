import time
import google.generativeai as genai
from google.generativeai.types import File

def upload_and_wait(path: str, mime_type: str = None) -> File:
    """
    Uploads a file to the Gemini File API and waits for it to be processed.
    """
    print(f"Uploading file: {path}...")
    if mime_type:
        file_obj = genai.upload_file(path, mime_type=mime_type)
    else:
        file_obj = genai.upload_file(path)
    
    print(f"File uploaded: {file_obj.name}")
    
    # Wait for processing
    while file_obj.state.name == "PROCESSING":
        print("Processing file...", end="\r")
        time.sleep(5)
        file_obj = genai.get_file(file_obj.name)
        
    if file_obj.state.name == "FAILED":
        raise ValueError(f"File processing failed: {file_obj.state.name}")
        
    print(f"\nFile is ready: {file_obj.name} (State: {file_obj.state.name})")
    return file_obj

def delete_file(file_name: str):
    """
    Deletes a file from the Gemini File API.
    """
    try:
        genai.delete_file(file_name)
        print(f"Deleted file: {file_name}")
    except Exception as e:
        print(f"Error deleting file {file_name}: {e}")
