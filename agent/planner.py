
import json
from datetime import datetime
from groq import Groq


class AIPlanner:

    def __init__(self, client):
        self.client = client

    def create_plan(self, goal):

        print("\n[PLANNER] Understanding your goal...")

        current_date = datetime.now().date().isoformat()

        prompt = f"""
        You are an intelligent AI task planner.

        Break the user's goal into 3 to 5 practical steps.

        User goal: {goal}
        Current date: {current_date}

        Return ONLY valid JSON in this format:

        {{
            "goal": "user goal",
            "steps": [
                {{
                    "id": 1,
                    "task": "task description",
                    "tool": "web_search",
                    "expected_output": "expected result",
                    "expression": ""
                }}
            ]
        }}

        Available tools:
        - web_search: Search the internet.
        - calculator: Perform mathematical calculations.
        - analysis: Analyze collected information.

        Rules:
        1. Use web_search when current information is needed.
        2. For latest developments, use the current date provided above.
        3. Respect any date range explicitly requested by the user.
        4. Use calculator only when calculations are required.
        5. For every calculator step, include an "expression"
           field containing a valid mathematical expression.
        6. For percentage increase, use the formula:
           ((new_value - old_value) / old_value) * 100.
        7. Use analysis for reasoning and summarization.
        8. Never invent research findings or claim research succeeded
           when web search returned no results.
        9. Create steps in the correct execution order.
        """

        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional AI planning assistant. Return valid JSON only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        result = response.choices[0].message.content

        try:
            plan = json.loads(result)

        except json.JSONDecodeError:
            start = result.find("{")
            end = result.rfind("}")

            if start == -1 or end == -1:
                raise ValueError("AI returned an invalid plan.")

            plan = json.loads(result[start:end + 1])

        if not isinstance(plan, dict):
            raise ValueError("Planner must return a JSON object.")

        if not isinstance(plan.get("steps"), list):
            raise ValueError("Planner did not return valid steps.")

        if not 1 <= len(plan["steps"]) <= 5:
            raise ValueError("Planner must return between 1 and 5 steps.")

        print("\n========== EXECUTION PLAN ==========")

        for step in plan["steps"]:
            print(
                f"{step['id']}. {step['task']} "
                f"[Tool: {step['tool']}]"
            )

            if step.get("tool") == "calculator":
                print("   Expression:", step.get("expression", ""))

        print("====================================\n")

        return plan
