from crewai import Task


def research_task(agent, topic: str) -> Task:
    return Task(
        description=(
            f"Identify 5-7 key facts about '{topic}'. Focus on recent basics "
            "and fundamentals. Return a bullet list of facts."
        ),
        expected_output="A bullet list of 5-7 concise, accurate facts.",
        agent=agent,
    )


def writing_task(agent) -> Task:
    return Task(
        description=(
            "Using the research notes, write a 3-paragraph summary: "
            "(1) brief intro, (2) key insights, (3) practical takeaway."
        ),
        expected_output="Three short paragraphs ending with a one-line takeaway.",
        agent=agent,
    )
