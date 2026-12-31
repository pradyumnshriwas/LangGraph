# LangGraph Greeting Example

A minimal Python example that builds and runs a single-node LangGraph state graph. The graph receives a name, adds a greeting to its state, and prints the result. It also prints ASCII and Mermaid representations of the graph and saves the Mermaid diagram as `grpah.png`.

## What it does

The graph has one node, `greeting`:

```text
START -> greeting -> END
```

The `greeting_node` reads `state["name"]` and produces:

```text
hellomohan, how are you
```

The current example invokes the graph with `{"name": "mohan"}`.

## Requirements

- Python 3
- `langgraph`
- `grandalf`

The dependencies are listed in `requirements.txt`.

## Setup

From the project directory, create and activate a virtual environment:

**Windows (PowerShell)**

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

## Run

```powershell
python graph.py
```

Running the script prints:

1. The resulting graph state.
2. An ASCII graph diagram.
3. The PNG byte content returned by Mermaid rendering.

It also attempts to save the rendered diagram to `grpah.png` in the project directory.

## Project files

- `graph.py` - builds, compiles, invokes, and visualizes the LangGraph.
- `requirements.txt` - Python dependencies.
- `grpah.png` - generated Mermaid graph image.
- `Dockerfile` - currently empty.

## Notes

- The greeting string currently has no space after `hello`.
- The generated image filename is spelled `grpah.png` in the code.
- Mermaid PNG rendering may require network access because LangGraph's rendering helper may call an external Mermaid service.