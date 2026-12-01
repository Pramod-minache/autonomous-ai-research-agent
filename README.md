# Autonomous AI Research Agent

## 1. Project Overview

The Autonomous AI Research Agent is a Python-based agentic AI system that accepts natural-language goals, creates an execution plan, uses external tools, handles failures, and generates structured research reports.

The project uses a Large Language Model (LLM) through the Groq API to plan tasks and analyze collected information.

## 2. Key Features

- **Autonomous Planning:** Breaks user goals into practical execution steps.
- **Web Search:** Retrieves current information from the internet using DuckDuckGo search.
- **Calculator Tool:** Performs mathematical calculations and percentage-increase calculations.
- **Tool Orchestration:** Executes different tools according to the generated plan.
- **Error Handling:** Detects failures and records execution errors.
- **Automatic Recovery:** Retries web searches using alternative queries.
- **Failure Simulation:** Supports deliberately simulated search timeouts to test recovery.
- **Structured Reporting:** Saves execution results as JSON files.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| AI Model API | Groq |
| Language Model | openai/gpt-oss-20b |
| Web Search | DuckDuckGo Search (DDGS) |
| Calculator | Python |
| Environment Variables | python-dotenv |
| Output Format | JSON |

## 4. Project Structure

```text
autonomous-ai-research-agent/
│
├── agent/
│   ├── planner.py
│   ├── executor.py
│   ├── error_handler.py
│   └── __init__.py
│
├── tools/
│   ├── web_search.py
│   ├── calculator.py
│   └── __init__.py
│
├── output/
│   └── Generated JSON reports
│
├── sample_runs/
│   └── Execution transcripts
│
├── main.py
├── test_groq.py
├── test_search.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 5. Installation and Setup

### Prerequisites

- Python 3.14
- Visual Studio Code
- Internet connection
- Groq API key

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd autonomous-ai-research-agent
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file in the project root.

Add your Groq API key using the variable name expected by the application:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API key to GitHub.

## 6. Running the Agent

Run the application:

```bash
python main.py
```

Enter a natural-language goal when prompted.

Example:

```text
Research the latest developments in Artificial Intelligence
in 2026. Summarize the top 3 developments and calculate
the percentage increase from 100 to 150.
```

The agent will:

1. Generate an execution plan.
2. Search the internet for relevant information.
3. Execute the required calculations.
4. Analyze the collected information.
5. Generate a structured report.
6. Save the report in the output directory.

## 7. Failure Recovery Testing

The project includes a deliberately simulated web search timeout to test error recovery.

Run the following commands in Windows PowerShell:

```powershell
$env:SIMULATE_SEARCH_FAILURE="1"
python test_search.py
```

Expected behavior:

- The first search attempt produces a simulated timeout.
- The agent detects the failure.
- The agent retries using alternative search queries.
- The agent continues until results are found or all attempts fail.

Disable failure simulation:

```powershell
Remove-Item Env:SIMULATE_SEARCH_FAILURE
```

## 8. Sample Input and Output

**Input:**

```text
Calculate the percentage increase from 100 to 150.
```

**Expected calculation:**

```text
((150 - 100) / 100) * 100
```

**Output:**

```text
50%
```

Research results and execution details are saved as JSON reports in the `output/` directory.

## 9. Limitations

- Search results depend on internet availability and the search provider.
- LLM-generated plans may occasionally require validation.
- Search snippets may not contain enough information to verify every research claim.
- The system does not guarantee that the selected top three developments are objectively the most important.
- The current system uses a limited set of tools.
- The agent does not have persistent conversational memory across executions.

## 10. Future Improvements

- Add more external tools and APIs.
- Implement source credibility scoring.
- Add automated fact-checking and citation verification.
- Implement persistent agent memory.
- Introduce unit tests and automated evaluation.
- Add a web-based user interface.
- Improve execution monitoring and retry strategies.

## 11. Conclusion

This project demonstrates the core principles of agentic AI, including autonomous planning, multi-tool execution, error detection, recovery, and structured reporting.

It provides a foundation for building more advanced autonomous AI systems capable of completing real-world multi-step tasks.