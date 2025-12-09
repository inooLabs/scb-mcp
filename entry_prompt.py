def scb_entry_prompt() -> str:
    return (
        """## SCB FastMCP Server
Access Statistics Sweden's PX-Web API v2 with a focused toolset and virtual folder browsing.

**WHAT'S INCLUDED:**
- **Virtual Folder Navigation**: `scb_browse_folders(folderId?)` browses a reconstructed tree built from `/tables` `paths` (no `/navigation`). Root `folderId` is `"root"`; other IDs are stable hashes of path segments.
- **Search**: `scb_search_tables(query, ...)` to find relevant tables; output is already formatted as `## Sheet: ... ##` text that slots into spreadsheets.
- **Metadata**: `scb_get_table_info(tableId)` and `scb_get_table_variables(tableId, variableName?)`.
- **Selection Helpers**: `scb_test_selection(tableId, selection)` auto-translates common English terms (region→Region, age→Alder, sex→Kon, year→Tid) and validates values.
- **Preview & Data**: `scb_preview_data(tableId, selection?)` emits the same `## Sheet` sections with a limited dataset plus preview notes; `scb_get_table_data(tableId, selection?)` returns the full export.
- **Utilities**: `scb_find_region_code(query, tableId?)` to resolve geographic codes; `scb_check_usage()` and `scb_get_api_status()` for limits and API config.

**RECOMMENDED WORKFLOW:**
1. **Discover**: `scb_browse_folders()` (virtual tree) or `scb_search_tables("your query")`.
2. **Explore**: `scb_get_table_info(tableId)` → `scb_get_table_variables(tableId)`.
3. **Validate**: `scb_test_selection(tableId, selection)`.
4. **Preview**: `scb_preview_data(tableId, selection)` to verify using the smaller sheet output.
5. **Fetch**: `scb_get_table_data(tableId, selection)` for the full multi-sheet export.

**NOTES:**
- Folder structure depends on language; IDs are language-specific.
- Client-side rate limiting is enforced; use `scb_check_usage()` to inspect window stats.

Selection examples:
- {'Region': ['1484'], 'Tid': ['2024']}  # Lerum municipality, latest year
- {'Region': ['*'], 'Tid': ['TOP(3)']}    # All regions, top 3 time periods
- {'Alder': ['tot'], 'Kon': ['1','2']}    # Total age, both sexes
"""
    )
