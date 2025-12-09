import sys
import traceback

from mcp.server.fastmcp import FastMCP

from entry_prompt import scb_entry_prompt
from tools import (
    scb_browse_folders,
    scb_check_usage,
    scb_find_region_code,
    scb_get_api_status,
    scb_get_table_data,
    scb_get_table_info,
    scb_get_table_variables,
    scb_preview_data,
    scb_search_regions,
    scb_search_tables,
    scb_test_selection,
)

mcp: FastMCP = FastMCP("SCBServer", port=8000, host="0.0.0.0")


mcp.tool()(scb_get_api_status)
mcp.tool()(scb_browse_folders)
mcp.tool()(scb_search_tables)
mcp.tool()(scb_get_table_info)
mcp.tool()(scb_get_table_data)
mcp.tool()(scb_check_usage)
mcp.tool()(scb_search_regions)
mcp.tool()(scb_get_table_variables)
mcp.tool()(scb_find_region_code)
mcp.tool()(scb_test_selection)
mcp.tool()(scb_preview_data)


mcp.prompt()(scb_entry_prompt)


def main():
    print("[SCB MCP] Starting SCBServer on streamable-http...", file=sys.stderr)
    try:
        mcp.run("streamable-http")
        print("[SCB MCP] Finished", file=sys.stderr)
    except Exception as e:
        print(f"[SCB MCP] Error {e}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
    finally:
        print("[SCB MCP] Exiting...", file=sys.stderr)


if __name__ == "__main__":
    main()
