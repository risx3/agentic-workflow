import argparse
from dotenv import load_dotenv


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(description="Basic CrewAI Agentic App")
    parser.add_argument("--topic", required=True, help="Topic to research and summarize")
    parser.add_argument("--dry-run", action="store_true", help="Do not call LLM; print plan only")
    args = parser.parse_args()

    if args.dry_run:
        # Avoid importing crewai for dry runs; just show the plan structure
        plan = {
            "agents": ["Researcher", "Writer"],
            "tasks": [
                f"Identify 5-7 key facts about '{args.topic}'. Focus on recent basics and fundamentals. Return a bullet list of facts.",
                "Using the research notes, write a 3-paragraph summary: (1) brief intro, (2) key insights, (3) practical takeaway.",
            ],
        }
        print("Dry run plan:")
        print(plan)
        return

    # Import only when we actually need to run with LLMs
    from agent_app.crew import run
    result = run(args.topic, dry_run=False)
    print(result)


if __name__ == "__main__":
    main()
