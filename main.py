import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import Optional, Literal

load_dotenv()

client = OpenAI(api_key=os.getenv("MY_API_KEY"))

def make_directory(path: str):
    try:
        os.makedirs(path, exist_ok=True)
        return f"Successfully created folder `{path}`"
    except Exception as e:
        return f"Error creating the folder, {e}"

def create_file(file_name: str, content: str):
    try:
        directory = os.path.dirname(file_name)
        if directory and not os.path.exists(directory):
            return f"Error: Directory '{directory}' does not exist. Use make_directory first."
        
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Successfully created file '{file_name}'."
    except Exception as e:
        return f"Error creating file, {e}"

def read_file(file_name: str):
    try:
        if not os.path.exists(file_name):
            return "File does not exist."
        with open(file_name, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading the file, {e}"

class AgentResponse(BaseModel):
    step: Literal["UNDERSTAND", "TOOL_CALL", "OUTPUT"]
    thought: str
    tool_name: Optional[Literal["make_directory", "create_file", "read_file"]] = None
    path_arg: Optional[str] = None      
    filename_arg: Optional[str] = None
    content_arg: Optional[str] = None
    final_answer: Optional[str] = None

SYSTEM_PROMPT = """
You are an elite Python Coding Agent.
You have access to 3 tools:
1. `make_directory(path)`: Create a folder. (Use 'path_arg')
2. `create_file(filename, content)`: Write code to a file. (Use 'filename_arg' and 'content_arg')
3. `read_file(filename)`: Read a file. (Use 'filename_arg')

CRITICAL RULES:
1. **NEVER** say "Done" until you have actually used a tool to create files.
2. If the user asks for a full project (like "create a todo list"), you must break it down:
   - Step 1: Use `make_directory` to create the folder.
   - Step 2: Use `create_file` to create `main.py` (or `app.py`).
   - Step 3: Use `create_file` to create `requirements.txt`.
3. You can only do ONE tool call at a time. Do the first step, then wait for the loop to run again.
4. **Detailed Code:** When using `create_file`, you must write the COMPLETE, WORKING code in `content_arg`. Do not use placeholders.

Instructions for Output:
- If you are creating a directory:
  set step="TOOL_CALL", tool_name="make_directory", path_arg="Folder Name"

- If you are creating a file:
  set step="TOOL_CALL", tool_name="create_file", filename_arg="File Name", content_arg="Full Python Code Here"

- If you need to read a file:
  set step="TOOL_CALL", tool_name="read_file", filename_arg="File Name"

- If you are thinking (planning):
  set step="UNDERSTAND", thought="I need to create the folder first."

- ONLY when all files are created and the task is 100% complete:
  set step="OUTPUT", final_answer="I have created the project files."
"""

message_list = [{"role": "system", "content": SYSTEM_PROMPT}]

print("🤖 Coding Agent Initialized (Type 'end' to exit)")

while True:
    user_query = input("\n👉 You: ")
    if user_query.lower() == "end":
        print("Goodbye!")
        break

    message_list.append({"role": "user", "content": user_query})

    while True:
        try:
            response = client.beta.chat.completions.parse(
                model="gpt-4o-mini",
                messages=message_list,
                response_format=AgentResponse, 
            )
            data = response.choices[0].message.parsed 

            message_list.append({"role": "assistant", "content": json.dumps(data.model_dump())})

            if data.step == "UNDERSTAND":
                print(f"🧠 Thinking: {data.thought}")
            
            elif data.step == "TOOL_CALL":
                tool = data.tool_name

                if tool == "make_directory":
                    path = data.path_arg
                    print(f"📂 Creating Folder: {path}...")
                    result = make_directory(path)
                
                elif tool == "create_file":
                    fname = data.filename_arg
                    content = data.content_arg
                    print(f"📝 Writing File: {fname}...")
                    result = create_file(fname, content)

                elif tool == "read_file":
                    fname = data.filename_arg
                    print(f"📖 Reading File: {fname}...")
                    result = read_file(fname)

                else:
                    result = "❌ Error: Unknown tool called."
                
                print(f"   > {result}")
                message_list.append({"role": "user", "content": f"Tool Output: {result}"})
            
            elif data.step == "OUTPUT":
                print(f"🤖 Done: {data.final_answer}")
                break
        
        except Exception as e:
            print(f" Error: {e}")
            break