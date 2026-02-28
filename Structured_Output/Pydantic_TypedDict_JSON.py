from typing import TypedDict, Optional, Literal, Annotated
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

class CoursePlanPydantic(BaseModel):
    title: str = Field(..., description="title of the course plan")
    description: str = Field(..., description="more details about the course plan")
    modules: list[str] = Field(..., description="sub topics or modules that are must to be covered under the topic")
    difficulty: Optional[Literal["beginner", "intermediate", "advance"]] = Field(..., description="Difficulty of the course between beginner, intermediate and advance")

class CoursePlanTypedDict(TypedDict):
    title: Annotated[str, "title of the course plan"]
    description: Annotated[str, "more details about the course plan"]
    modules: Annotated[list[str], "sub topics or modules that are must to be covered under the topic"]
    difficulty: Annotated[Optional[Literal["beginner", "intermediate", "advance"]], "Difficulty of the course between beginner, intermediate and advance"]

json_schema = {
    "title": "course_plan",
    "type": "object",
    "properties" : {
        "title": {
            "type": "string",
            "description": "title of the course plan"
        },
        "description": {
            "type": "string",
            "description": "more details about the course plan",
        },
        "modules": {
            "type": ["array", "null"],
            "items": {
                "type": "string"
            }
        },
        "difficulty": {
            "type" : "string",
            "enum": ["beginner", "intermediate", "advance"]
        }
    },
    "required": ["title", "description", "modules"]
}

def main():
    model = ChatGroq(model="llama-3.1-8b-instant", max_retries=2)

    # Using JSON Schema
    # llm = model.with_structured_output(json_schema)
    # Using Pydantic Schema
    # llm = model.with_structured_output(CoursePlanPydantic)
    # Using Typed Dictionary
    llm = model.with_structured_output(CoursePlanTypedDict)

    # with_structured_output ( METHOD = JSON_MODE || Function Calling )
    # models without structured outputs -> 
    res = llm.invoke("""Draft a Course plan for learning Pydantic from scratch""")
    print(res)


if __name__ == "__main__":
    main()