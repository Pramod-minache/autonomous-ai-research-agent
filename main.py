
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

from agent.planner import AIPlanner
from agent.executor import AgentExecutor


def save_report(goal, plan, results):

    os.makedirs("output", exist_ok=True)

    report = {
        "goal": goal,
        "generated_at": datetime.now().isoformat(),
        "execution_plan": plan,
        "execution_results": results
    }

    filename = datetime.now().strftime(
        "output/report_%Y%m%d_%H%M%S.json"
    )

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print(f"\n[REPORT] Saved successfully: {filename}")

    return filename


def main():

    print("\n======================================")
    print("   AUTONOMOUS AI RESEARCH AGENT")
    print("======================================")

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("[ERROR] GROQ_API_KEY not found in .env")
        return

    client = Groq(api_key=api_key)

    # Step 1: Get user goal
    goal = input("\nEnter your research goal: ").strip()

    if not goal:
        print("[ERROR] Please enter a valid research goal.")
        return

    # Step 2: Create AI plan
    planner = AIPlanner(client)

    try:
        plan = planner.create_plan(goal)
    except Exception as error:
        print(f"[PLANNER ERROR] {error}")
        return

    # Step 3: Execute the plan
    executor = AgentExecutor(client)

    results = executor.execute_plan(plan)

    # Step 4: Save structured report
    filename = save_report(goal, plan, results)

    # Step 5: Display final summary
    print("\n======================================")
    print("          FINAL EXECUTION REPORT")
    print("======================================")

    for result in results:
        print(f"\nStep {result['step']}: {result['task']}")
        print(f"Tool: {result['tool']}")

        output = result["output"]

        if isinstance(output, list):
            for item in output:
                print("\nTitle:", item.get("title", ""))
                print("URL:", item.get("url", ""))
                print("Summary:", item.get("snippet", ""))
        else:
            print("Output:", output)

    print("\n======================================")
    print("RESEARCH AGENT FINISHED")
    print("Report:", filename)
    print("======================================")


if __name__ == "__main__":
    main()
