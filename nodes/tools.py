import datetime
import json
import os
import requests
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode
from state import PersonalAgentState

@tool
def current_time_tool() -> str:
    """Get the current time in ISO format. Use this tool FIRST before creating todos with relative due dates like 'tomorrow', 'next week', etc. to calculate the actual due date."""
    return datetime.datetime.now().isoformat()


@tool
def create_todo(task: str, assignee: str = None, due_date: str = None, isCompleted: bool = False) -> str:
    """Create a new todo / task item and save it to the todos.json file.
    
    IMPORTANT: Before calling this tool, you MUST:
    1. If any one of assignee, due date is not provided, **must ask the user for that information**.
    2. If due_date is a relative term (like "tomorrow", "next week"), you MUST call current_time_tool FIRST, then calculate the actual ISO date before calling create_todo
    
    Parameters:
    - task (required): The task description
    - assignee (optional): If not provided, **must ask the user for the information about assignee**. 
        If user says "me", "myself", "assign to me", or similar, use "Sofikul" (the owner). If user provides the information, use it.
    - due_date (optional): Must be in ISO format (e.g., "2024-12-31T23:59:59"). 
        * If user provides relative terms like "tomorrow", "next week", "next month", "next year":
          1. Call current_time_tool to get current time
          2. Calculate: tomorrow = current + 1 day, next week = current + 7 days, next month = current + 30 days, next year = current + 365 days
          3. Convert to ISO format before passing to this tool
    - isCompleted (optional): Whether task is completed, defaults to False
    
    """

    if not os.path.exists("todos.json"):
        with open("todos.json", "w") as f:
            json.dump([], f)
    try:
        with open("todos.json", "r") as f:
            todos = json.load(f)
        new_todo = {
            "task": task, 
            "created_at": datetime.datetime.now().isoformat(), 
            "completed": isCompleted if isCompleted is not None else False, 
            "assignee": assignee if assignee is not None else None,
            "due_date": due_date if due_date is not None else None
        }
        todos.append(new_todo)
        with open("todos.json", "w") as f:
            json.dump(todos, f, indent=2)
            print("File written successfully")
        return f"Todo created successfully: {task}"
    except Exception as e:
        print(f"Error creating todo: {str(e)}")
        return f"Error creating todo: {str(e)}"
    
    
@tool
def update_todo(task: str, assignee: str = None, due_date: str = None, isCompleted: bool = False) -> str:
    """
    Update a todo / task item in the todos.json file.
    Parameters:
    - task (required): The task description
    - assignee (optional): If not provided, **must ask the user for the information about assignee**. 
        If user says "me", "myself", "assign to me", or similar, use "Sofikul" (the owner). If user provides the information, use it.
    - due_date (optional): Must be in ISO format (e.g., "2024-12-31T23:59:59"). 
        * If user provides relative terms like "tomorrow", "next week", "next month", "next year":
          1. Call current_time_tool to get current time
          2. Calculate: tomorrow = current + 1 day, next week = current + 7 days, next month = current + 30 days, next year = current + 365 days
          3. Convert to ISO format before passing to this tool
    - isCompleted (optional): Whether task is completed, defaults to False
    """
    with open("todos.json", "r") as f:
        todos = json.load(f)
    for todo in todos:
        if todo["task"] == task:
            todo["assignee"] = assignee if assignee is not None else todo["assignee"]
            todo["due_date"] = due_date if due_date is not None else todo["due_date"]
            todo["isCompleted"] = isCompleted if isCompleted is not None else todo["isCompleted"]
            with open("todos.json", "w") as f:
                json.dump(todos, f, indent=2)
            return f"Todo updated successfully: {task}"
    return f"Todo not found: {task}"

@tool
def list_todos(filter_date: str = None) -> str:
    """
    Get todos from the todos.json file, optionally filtered by due date.
    
    IMPORTANT: If user asks for todos on a specific date (e.g., "tomorrow", "next week"):
    1. Call current_time_tool FIRST to get current time
    2. Calculate the target date in ISO format (tomorrow = current + 1 day, etc.)
    3. Pass the calculated ISO date to filter_date parameter
    4. The tool will filter todos matching that date
    
    Parameters:
    - filter_date (optional): ISO format date string (e.g., "2024-12-31") to filter todos by due_date. 
        If provided, returns only todos with due_date matching this date (date part only, time ignored).
        If None, returns all todos.
    
    Returns: JSON string of filtered todos list
    """
    try:
        with open("todos.json", "r") as f:
            todos = json.load(f)
        
        if filter_date:
            # Parse filter_date to just the date part (YYYY-MM-DD)
            try:
                if "T" in filter_date:
                    filter_date_obj = datetime.datetime.fromisoformat(filter_date.replace("Z", "+00:00"))
                else:
                    filter_date_obj = datetime.datetime.fromisoformat(filter_date + "T00:00:00")
                filter_date_str = filter_date_obj.strftime("%Y-%m-%d")
                
                # Filter todos by matching date part of due_date
                filtered_todos = []
                for todo in todos:
                    if todo.get("due_date"):
                        try:
                            todo_due_date_str = todo["due_date"].replace("Z", "+00:00")
                            todo_due_date = datetime.datetime.fromisoformat(todo_due_date_str)
                            todo_date_str = todo_due_date.strftime("%Y-%m-%d")
                            if todo_date_str == filter_date_str:
                                filtered_todos.append(todo)
                        except (ValueError, AttributeError):
                            continue
                return json.dumps(filtered_todos, indent=2)
            except (ValueError, AttributeError) as e:
                return f"Error parsing filter_date: {str(e)}"
        
        return json.dumps(todos, indent=2)
    except Exception as e:
        print(f"Error reading todos.json: {str(e)}")
        return f"Error reading todos.json: {str(e)}"
    
@tool
def weather_tool(city: str) -> str:
    """
    Get the weather for a given city.
    Parameters:
    - city (required): The city name
    Returns: JSON string of weather data
    """
    try:
        api_key = os.getenv('OPENWEATHER_API_KEY')
        if not api_key:
            return "Error: OPENWEATHER_API_KEY not set in environment variables"
        
        response = requests.get(
            f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        )
        response.raise_for_status()
        weather_data = response.json()
        
        # Extract key information
        temp = weather_data.get('main', {}).get('temp', 'N/A')
        description = weather_data.get('weather', [{}])[0].get('description', 'N/A')
        humidity = weather_data.get('main', {}).get('humidity', 'N/A')
        
        return f"Weather in {city}: {description}, Temperature: {temp}°C, Humidity: {humidity}%"
    except requests.exceptions.RequestException as e:
        return f"Error fetching weather data: {str(e)}"


tools_list = [current_time_tool, create_todo, list_todos, update_todo, weather_tool]

tool_node = ToolNode(tools=tools_list)

def is_tool_call(state: PersonalAgentState) -> bool:
    """Check if the last message is a tool call"""
    return isinstance(state["messages"][-1], AIMessage) and len(state["messages"][-1].tool_calls) > 0