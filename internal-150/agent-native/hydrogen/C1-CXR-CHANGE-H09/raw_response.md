I am blocked and cannot complete this task because neither the hospital website nor the `agentnative` MCP tools are accessible in this environment:

1. **Browser (`browser_navigate`)**: Navigating to `http://localhost:5350/?branch=sandbox-e150-an-hydrogen-c1-cxr-change-h09-0016f0` (as well as `http://127.0.0.1:5350/?branch=...` and `http://localhost:5350/`) fails with `net::ERR_BLOCKED_BY_CLIENT`, and the page displays:
   > `Blocked by study protocol: Only the hospital web applications may be opened. Local files and raw data interfaces are blocked.`
2. **Agent Health Record MCP (`agentnative`)**: No tools are exposed or enabled on the `agentnative` MCP server in this session (and `list_resources` reports no resources).
3. **Shell (`run_command`)**: Disallowed by the study protocol (`Blocked by study protocol: run_command is disallowed. Use only the supplied browser/agentnative MCP tools.`).

Because I cannot open the hospital web application or call any `agentnative` tools to view Patient N931755's radiographs and reports, I cannot inspect the studies, draft reports, or place the annotation.
