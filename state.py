from typing import TypedDict, Annotated, operator

from langchain_core.messages import BaseMessage

class PersonalAgentState(TypedDict):
    messages: Annotated[list[BaseMessage], operator.add]
    