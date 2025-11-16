from crewai import Crew, Process
from .agents import researcher, writer
from .tasks import research_task, writing_task


def build_crew(topic: str) -> Crew:
    r = researcher()
    w = writer()
    tasks = [
        research_task(r, topic),
        writing_task(w),
    ]
    return Crew(
        agents=[r, w],
        tasks=tasks,
        process=Process.sequential,
    )


def run(topic: str, dry_run: bool = False):
    crew = build_crew(topic)
    if dry_run:
        return {
            "agents": [a.role for a in crew.agents],
            "tasks": [t.description for t in crew.tasks],
        }
    return crew.kickoff()
