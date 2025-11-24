import os
import json
import time
import glob
import google.generativeai as genai
from dotenv import load_dotenv
from utils import upload_and_wait, delete_file
from task_registry import get_task_config

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("Please set GEMINI_API_KEY in your .env file")

genai.configure(api_key=API_KEY)

def run_batch_task(
    inputs_folder: str,
    example_video_path: str,
    example_json_path: str,
    task_name: str = "default"
):
    """
    Uploads the example ONCE, then processes all videos in the inputs_folder recursively.
    """
    
    # 1. Load Example Data
    print(f"Loading example JSON from {example_json_path}...")
    with open(example_json_path, 'r', encoding='utf-8') as f:
        example_json_content = json.load(f)

    example_video_file = None

    try:
        # 2. Upload Example Video (Only Once)
        print(f"\n=== Step 1: Uploading Example Video (One-time setup) ===")
        print(f"File: {example_video_path}")
        example_video_file = upload_and_wait(example_video_path)
        
        # 3. Initialize Model
        model_name = "gemini-3-pro" 
        print(f"--- Initializing Model ({model_name}) ---")
        
        model = genai.GenerativeModel(
            model_name=model_name,
            generation_config={"response_mime_type": "application/json"}
        )

        # 4. Find all target videos in the inputs folder (Recursive)
        video_extensions = ['*.mp4', '*.mov', '*.avi', '*.mkv']
        target_files = []
        for ext in video_extensions:
            # Use recursive glob to find files in subdirectories
            search_pattern = os.path.join(inputs_folder, "**", ext)
            target_files.extend(glob.glob(search_pattern, recursive=True))
        
        if not target_files:
            print(f"No video files found in {inputs_folder}")
            return

        print(f"\n=== Step 2: Found {len(target_files)} target videos to process ===")

        # 5. Process Loop
        for i, target_path in enumerate(target_files):
            print(f"\n>>> Processing video {i+1}/{len(target_files)}: {os.path.basename(target_path)}")
            target_video_file = None
            
            try:
                # Upload Target
                target_video_file = upload_and_wait(target_path)
                
                # Get Prompt from Registry
                prompt, _ = get_task_config(
                    task_name, 
                    example_video_file, 
                    example_json_content, 
                    target_video_file
                )
                
                # Generate
                print(f"Generating analysis (Task: {task_name})...")
                response = model.generate_content(prompt, request_options={"timeout": 1200})
                
                # Save Result
                # Calculate relative path to mirror structure
                rel_path = os.path.relpath(target_path, inputs_folder)
                rel_dir = os.path.dirname(rel_path)
                
                # Output directory: data/outputs/{rel_dir}
                output_dir = os.path.join("data", "outputs", rel_dir)
                os.makedirs(output_dir, exist_ok=True)
                
                # Output filename: {task_name}_{rel_dir_underscored}_{filename}.json
                file_stem = os.path.splitext(os.path.basename(target_path))[0]
                
                if rel_dir:
                    # Replace path separators with underscores for the filename part
                    path_part = rel_dir.replace(os.sep, "_")
                    output_filename_str = f"{task_name}_{path_part}_{file_stem}.json"
                else:
                    output_filename_str = f"{task_name}_{file_stem}.json"
                
                output_filename = os.path.join(output_dir, output_filename_str)
                
                with open(output_filename, "w", encoding="utf-8") as f:
                    f.write(response.text)
                print(f"✅ Result saved to {output_filename}")

            except Exception as e:
                print(f"❌ Error processing {target_path}: {e}")
            
            finally:
                # Delete Target Video immediately to save storage/clutter
                if target_video_file:
                    delete_file(target_video_file.name)

    except Exception as e:
        print(f"Critical Error: {e}")
    
    finally:
        # 6. Cleanup Example Video at the very end
        if example_video_file:
            print("\n=== Step 3: Cleanup Example Video ===")
            delete_file(example_video_file.name)

if __name__ == "__main__":
    # Define paths
    EXAMPLE_VIDEO = os.path.join("data", "examples", "example_clip.mp4")
    EXAMPLE_JSON = os.path.join("data", "examples", "sample_analysis.json")
    
    # Now pointing to the folder, not a specific file
    INPUTS_FOLDER = os.path.join("data", "inputs")
    
    # Check if example files exist
    if os.path.exists(EXAMPLE_VIDEO) and os.path.exists(EXAMPLE_JSON):
        # Run batch processing
        # You can change task_name="default" to your custom task name
        run_batch_task(INPUTS_FOLDER, EXAMPLE_VIDEO, EXAMPLE_JSON, task_name="Understanding_Scoreboard_Single")
    else:
        print("Error: Example files not found.")
        print(f"Please ensure {EXAMPLE_VIDEO} and {EXAMPLE_JSON} exist.")
