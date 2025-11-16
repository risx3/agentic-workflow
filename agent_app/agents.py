from crewai import Agent
from .llm import build_llm


def researcher() -> Agent:
    return Agent(
        role="Researcher",
        goal="Gather concise, accurate facts about a topic.",
        backstory="You excel at quick, accurate, web-independent research.",
        allow_delegation=False,
        llm=build_llm(),
    )


def writer() -> Agent:
    return Agent(
        role="Writer",
        goal="Produce a crisp 3-paragraph summary from notes.",
        backstory="You write clear, structured summaries that are easy to scan.",
        allow_delegation=False,
        llm=build_llm(),
    )
