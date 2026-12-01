
from tools.web_search import search_web
from tools.calculator import calculate
from agent.error_handler import AgentErrorHandler
from agent.error_handler import ErrorHandler
error_handler = ErrorHandler(max_retries=3)

class AgentExecutor:

    def __init__(self, client):
        self.client = client
        self.error_handler = AgentErrorHandler(max_retries=2)

    def execute_plan(self, plan):

        print("\n========== EXECUTION STARTED ==========")

        steps = plan.get("steps", []) if isinstance(plan, dict) else plan
        results = []

        for index, step in enumerate(steps, start=1):

            task = step.get("task", step.get("description", ""))
            tool_name = step.get("tool", "").lower()

            print(f"\n--- Step {index} ---")
            print("Task:", task)
            print("Tool:", tool_name)

            try:

                if "web" in tool_name or "search" in tool_name:

                    output = self.error_handler.execute_with_retry(
                        search_web,
                        task
                    )

                elif "calculator" in tool_name or "calc" in tool_name:

                    expression = step.get("expression", task)

                    output = self.error_handler.execute_with_retry(
                        calculate,
                        expression
                    )

                elif "analysis" in tool_name:

                    research_results = [
                        result for result in results
                        if ("search" in result["tool"] or "web" in result["tool"])
                        and isinstance(result["output"], list)
                        and len(result["output"]) > 0
                    ]

                    if not research_results:

                        output = (
                            "Analysis skipped: no verified web research "
                            "results were retrieved."
                        )

                    else:

                        context = str(results)

                        response = self.client.chat.completions.create(
                            model="openai/gpt-oss-20b",
                            messages=[
                                {
                                    "role": "system",
                                    "content": (
                                        "You are a careful research analyst. "
                                        "Use only supplied research results. "
                                        "Do not search the web or call tools. "
                                        "Never invent facts or sources. "
                                        "Mention uncertainty where evidence "
                                        "is insufficient."
                                    )
                                },
                                {
                                    "role": "user",
                                    "content": (
                                        f"User task: {task}\n\n"
                                        f"Collected results:\n{context}\n\n"
                                        "Write a structured report."
                                    )
                                }
                            ],
                            temperature=0.2
                        )

                        output = response.choices[0].message.content

                else:

                    output = f"Error: Unknown tool '{tool_name}'"

                results.append({
                    "step": index,
                    "task": task,
                    "tool": tool_name,
                    "output": output
                })

                if isinstance(output, str) and output.startswith("Error:"):
                    print("[WARNING] Step failed after recovery attempts.")
                elif isinstance(output, str) and output.startswith("Analysis skipped"):
                    print("[WARNING] Analysis skipped.")
                else:
                    print("[SUCCESS] Step completed.")

            except Exception as error:

                print("[EXECUTION ERROR]", error)

                results.append({
                    "step": index,
                    "task": task,
                    "tool": tool_name,
                    "output": f"Error: {error}"
                })

        print("\n========== EXECUTION FINISHED ==========")

        return results
