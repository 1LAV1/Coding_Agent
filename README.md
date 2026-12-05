# Terminal AI Coding Agent

An AI-powered coding assistant that runs directly in your terminal. It can understand your project structure, interact with files, execute approved commands, search source code, and help with development tasks using an LLM and a tool-calling architecture.

## Features

- **Interactive Terminal Interface** – Communicate with the coding agent through your terminal.
- **LLM Integration** – Connect to an OpenAI-compatible API.
- **Tool Calling** – The LLM can select and execute registered Python tools.
- **Filesystem Operations**
  - List project files
  - Read files
  - Create files
  - Edit files
  - Delete files
  - Approval-based file modifications
- **Project Understanding**
  - Generate project directory trees
  - Search source code
  - Find functions and classes
  - Read specific source-code sections
  - Generate project summaries
- **Terminal Operations**
  - Execute approved commands
  - Run Python tests using pytest
- **Git Integration**
  - Check changed files
  - Inspect Git status and diffs
- **Conversation History** – Maintain context across multiple interactions.
- **Safety Mechanisms** – Workspace restrictions, command validation, execution timeouts, and approval checks.

## Requirements

- Python 3.11 or newer
- Git
- An OpenAI-compatible LLM API or local LLM server
- pip

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_PROJECT_DIRECTORY
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv ai
ai\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv ai
source ai/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
API_KEY=your_api_key
BASE_URL=your_llm_api_base_url
MODEL_NAME=your_model_name
```

Configure these values according to your LLM provider.

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Run the agent

```bash
python main.py
```

## Usage

Once the agent starts, enter your instructions directly into the terminal.

### Example prompts

**Project understanding**

```text
Show me my project structure.
```

**File operations**

```text
Create a Python file called hello.py.
```

```text
Read the contents of main.py.
```

**Code search**

```text
Find all functions in my project.
```

```text
Search for the word execute_tool in my Python files.
```

**Testing**

```text
Run my project tests.
```

**Git operations**

```text
Show me my changed files.
```

To exit the agent:

```text
exit
```

## Project Structure

```text
coding_agent/
│
├── agent/
│   ├── core.py
│   ├── context.py
│   ├── memory.py
│   └── planner.py
│
├── llm/
│   ├── client.py
│   └── prompts.py
│
├── tools/
│   ├── calculator.py
│   ├── code_base.py
│   ├── filesystem.py
│   ├── git_tools.py
│   ├── registry.py
│   ├── schemas.py
│   ├── search.py
│   └── terminal.py
│
├── terminal_ui/
├── tests/
├── utilities/
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

## Safety

This project includes several safeguards:

- Filesystem operations are restricted to the project workspace.
- File modifications require approval where applicable.
- Terminal commands are validated against an allowlist.
- Command execution uses timeouts.
- Sensitive files and directories are excluded from project listings.

Always review proposed file changes and commands before approving them.

## Development Status

This project is actively under development. New features, improvements, and reliability enhancements are being added incrementally.

Some planned capabilities may not yet be implemented.

## Contributing

Contributions, suggestions, bug reports, and feature requests are welcome!

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Run the tests.
5. Submit a pull request.

## License

Add your preferred open-source license here, such as MIT, before publishing the project.

---

**Built with Python and LLM tool calling.**
