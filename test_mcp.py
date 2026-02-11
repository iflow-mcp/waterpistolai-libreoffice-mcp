#!/usr/bin/env python3
"""Test script for LibreOffice MCP"""
import sys
import json
import asyncio
from libreoffice import mcp

async def test_tools():
    """Test MCP tools"""
    print("=== MCP Server Info ===")
    print(f"Server Name: {mcp.name}")

    # Get tools list using list_tools method
    tools = await mcp.list_tools()
    
    # tools is a list, not an object with tools attribute
    print(f"\nTotal Tools: {len(tools)}")
    print("\nTools List:")
    for t in tools:
        print(f"  - {t.name}: {t.description[:60] if t.description else 'No description'}...")

    # Output as JSON for verification
    result = {
        "success": True,
        "tools_count": len(tools),
        "tools": [{"name": t.name, "description": t.description} for t in tools]
    }
    print("\n" + "="*50)
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    asyncio.run(test_tools())