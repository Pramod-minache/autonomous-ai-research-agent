
import time


class ErrorHandler:

    def __init__(self, max_retries=3, delay=2):
        self.max_retries = max_retries
        self.delay = delay

    def execute_with_retry(self, function, *args, **kwargs):

        for attempt in range(1, self.max_retries + 1):
            try:
                return function(*args, **kwargs)

            except Exception as error:
                print(
                    f"[ERROR HANDLER] Attempt {attempt} failed: {error}"
                )

                if attempt < self.max_retries:
                    print("[ERROR HANDLER] Retrying...")
                    time.sleep(self.delay)
                else:
                    print("[ERROR HANDLER] All retries exhausted.")

        return None

    def handle(self, error, task=""):
        print("[ERROR HANDLER]", task, error)
        return {
            "status": "error",
            "task": task,
            "message": str(error)
        }


# Support both class names
AgentErrorHandler = ErrorHandler
