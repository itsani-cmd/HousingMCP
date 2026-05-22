# Housing MCP Server

MCP server for searching Pittsburgh apartments near CMU (Wean Hall).

## Setup

```bash
cd ~/projects/housing-mcp
pip install -e .
```

## Run standalone

```bash
mcp run server.py
```

## Add to Claude Code

Add this to your `.claude/settings.json`:

```json
{
  "mcpServers": {
    "housing-search": {
      "command": "python3",
      "args": ["/Users/animurth/projects/housing-mcp/server.py"]
    }
  }
}
```

## Tools

- `search_housing` — Filter by neighborhood, price, bedrooms, bathrooms
- `list_by_neighborhood` — See all listings grouped by location
- `get_neighborhoods` — Overview of available neighborhoods
- `get_listing_details` — Full details for a specific address
