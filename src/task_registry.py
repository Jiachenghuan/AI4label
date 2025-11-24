import json

def get_task_config(task_name, example_video_file, example_json_content, target_video_file):
    """
    Returns a tuple: (prompt_list, output_folder_name)
    
    Args:
        task_name (str): The name of the task to run.
        example_video_file (genai.types.File): The uploaded example video file object.
        example_json_content (dict): The content of the example JSON.
        target_video_file (genai.types.File): The uploaded target video file object.
    """
    
    json_str = json.dumps(example_json_content, indent=2)
    
    # --- Task Definitions ---
    
    if task_name == "Understanding_Scoreboard_Single":
        output_folder = "Understanding_Scoreboard_Single"
        prompt = [
            "Role: You are an expert AI assistant for sports video analysis.",
            "Task: Analyze the video to find specific segments where a **scoreboard occupies the entire screen or a significant portion of the screen**.",
            "For each identified segment:",
            "1. Record the start and end timestamps.",
            "2. Analyze the content of the scoreboard (scores, time, period, stats, etc.).",
            "3. Generate a specific question to test if a viewer understands the current game status based on that scoreboard.",
            
            "--- ONE-SHOT EXAMPLE START ---",
            "I will provide you with an example video and its corresponding analysis JSON to demonstrate the expected output format and logic.",
            "Example Video:",
            example_video_file,
            "Example Analysis JSON:",
            json_str,
            "--- ONE-SHOT EXAMPLE END ---",
            
            "--- TARGET TASK ---",
            "Now, apply the same logic to the following Target Video.",
            "Find all full-screen/large scoreboard moments and generate questions.",
            "Target Video:",
            target_video_file,
            
            "Output the result strictly in the same JSON format as the example."
        ]
        return prompt, output_folder

    elif task_name == "Understanding_Scoreboard_Multiple":
        output_folder = "Understanding_Scoreboard_Multiple"
        prompt = [
            "Role: You are an expert AI assistant for sports video analysis.",
            "Task: Analyze the video to find instances where **two distinct scoreboard screens** appear sequentially (occupying the entire or significant portion of the screen).",
            "Focus: You need to identify the information changes between these two consecutive scoreboard appearances.",
            "For each identified pair/sequence:",
            "1. Record the timestamps for both Scoreboard A (first appearance) and Scoreboard B (second appearance).",
            "2. Compare the data (score changes, time elapsed, player stats updates, etc.).",
            "3. Generate a question that tests the viewer's ability to identify these changes or infer what happened in between (e.g., 'How many points did the home team score between these two scoreboard views?').",
            
            "--- ONE-SHOT EXAMPLE START ---",
            "I will provide you with an example video and its corresponding analysis JSON to demonstrate the expected output format and logic.",
            "Example Video:",
            example_video_file,
            "Example Analysis JSON:",
            json_str,
            "--- ONE-SHOT EXAMPLE END ---",
            
            "--- TARGET TASK ---",
            "Now, apply the same logic to the following Target Video.",
            "Find consecutive scoreboard sequences and generate comparison-based questions.",
            "Target Video:",
            target_video_file,
            
            "Output the result strictly in the same JSON format as the example."
        ]
        return prompt, output_folder

    elif task_name == "Understanding_Objects_Spatial_Relationships":
        output_folder = "Understanding_Objects_Spatial_Relationships"
        prompt = [
            "Role: You are an expert AI assistant for sports video analysis.",
            "Task: Analyze the video to find segments where **spatial relationships** between players or between players and objects (ball, goal, lines, etc.) are clearly visible and significant.",
            "Focus: Identify clear positioning scenarios (e.g., Player A is to the left of Player B, Player C is behind the defender, the ball is between two players).",
            "For each identified segment:",
            "1. Record the start and end timestamps.",
            "2. Describe the specific spatial arrangement in detail.",
            "3. Generate a question that tests the viewer's understanding of these spatial relationships (e.g., 'Is the striker standing to the left or right of the defender in this frame?').",
            
            "--- ONE-SHOT EXAMPLE START ---",
            "I will provide you with an example video and its corresponding analysis JSON to demonstrate the expected output format and logic.",
            "Example Video:",
            example_video_file,
            "Example Analysis JSON:",
            json_str,
            "--- ONE-SHOT EXAMPLE END ---",
            
            "--- TARGET TASK ---",
            "Now, apply the same logic to the following Target Video.",
            "Find clear spatial relationship moments and generate questions.",
            "Target Video:",
            target_video_file,
            
            "Output the result strictly in the same JSON format as the example."
        ]
        return prompt, output_folder

    elif task_name == "Understanding_Spatial_Temporal_Grounding":
        output_folder = "Understanding_Spatial_Temporal_Grounding"
        prompt = [
            "Role: You are an expert AI assistant for sports video analysis.",
            "Task: Analyze the video to identify distinct, self-contained events or actions that can be **precisely described by a natural language sentence** (e.g., 'The second dive by the Chinese team player', 'A successful three-point shot by Curry').",
            "Focus: Find segments that are suitable for 'Video Grounding' tasks - where a text query maps to a specific time range.",
            "For each identified segment:",
            "1. Record the precise start and end timestamps.",
            "2. Provide a concise but descriptive summary sentence (the 'query' or 'caption').",
            "3. Ensure the segment captures the complete action from start to finish.",
            
            "--- ONE-SHOT EXAMPLE START ---",
            "I will provide you with an example video and its corresponding analysis JSON to demonstrate the expected output format and logic.",
            "Example Video:",
            example_video_file,
            "Example Analysis JSON:",
            json_str,
            "--- ONE-SHOT EXAMPLE END ---",
            
            "--- TARGET TASK ---",
            "Now, apply the same logic to the following Target Video.",
            "Identify distinct events and provide their temporal grounding (timestamps) and textual descriptions.",
            "Target Video:",
            target_video_file,
            
            "Output the result strictly in the same JSON format as the example."
        ]
        return prompt, output_folder

    elif task_name == "Understanding_Continuous_Actions_Caption":
        output_folder = "Understanding_Continuous_Actions_Caption"
        prompt = [
            "Role: You are an expert AI assistant for sports video analysis.",
            "Task: Analyze the video to find segments containing a **sequence of continuous actions** performed by athletes (e.g., a dressage routine in equestrianism, a gymnastics floor exercise, a dribbling sequence in soccer).",
            "Focus: Identify segments where multiple actions flow into each other, forming a coherent sequence that can be described narratively.",
            "For each identified segment:",
            "1. Record the start and end timestamps.",
            "2. Generate a detailed caption that describes the **entire sequence of actions** in chronological order.",
            "3. Ensure the description captures the flow and transition between individual movements.",
            
            "--- ONE-SHOT EXAMPLE START ---",
            "I will provide you with an example video and its corresponding analysis JSON to demonstrate the expected output format and logic.",
            "Example Video:",
            example_video_file,
            "Example Analysis JSON:",
            json_str,
            "--- ONE-SHOT EXAMPLE END ---",
            
            "--- TARGET TASK ---",
            "Now, apply the same logic to the following Target Video.",
            "Find continuous action sequences and generate detailed narrative captions.",
            "Target Video:",
            target_video_file,
            
            "Output the result strictly in the same JSON format as the example."
        ]
        return prompt, output_folder

    elif task_name == "Understanding_Continuous_Events_Caption":
        output_folder = "Understanding_Continuous_Events_Caption"
        prompt = [
            "Role: You are an expert AI assistant for sports video analysis.",
            "Task: Analyze the video to find segments containing a **sequence of continuous events** occurring on the field (e.g., a basketball possession involving passing, screening, and shooting; a football attacking play).",
            "Focus: Unlike 'Continuous Actions' which focuses on a single athlete's movements, this task focuses on the **interaction between multiple players/teams and the flow of the game**.",
            "For each identified segment:",
            "1. Record the start and end timestamps.",
            "2. Generate a detailed caption that describes the **sequence of events** (who did what, how the play developed, the outcome).",
            "3. Ensure the description captures the tactical flow and key interactions.",
            
            "--- ONE-SHOT EXAMPLE START ---",
            "I will provide you with an example video and its corresponding analysis JSON to demonstrate the expected output format and logic.",
            "Example Video:",
            example_video_file,
            "Example Analysis JSON:",
            json_str,
            "--- ONE-SHOT EXAMPLE END ---",
            
            "--- TARGET TASK ---",
            "Now, apply the same logic to the following Target Video.",
            "Find continuous event sequences (gameplay flow) and generate detailed narrative captions.",
            "Target Video:",
            target_video_file,
            
            "Output the result strictly in the same JSON format as the example."
        ]
        return prompt, output_folder

    # You can add more elif blocks here for other task types
    
    else:
        raise ValueError(f"Unknown task name: {task_name}")
