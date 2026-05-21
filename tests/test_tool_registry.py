"""Tests for tool definitions and dispatch."""

import json

import pytest

from app.agent.tools import TOOL_DEFINITIONS, TOOL_DISPATCH


class TestToolDefinitions:

    def test_all_tools_have_dispatch_handlers(self):
        """Every defined tool must have a matching dispatch function."""
        defined_names = {t["name"] for t in TOOL_DEFINITIONS}
        dispatch_names = set(TOOL_DISPATCH.keys())
        assert defined_names == dispatch_names, (
            f"Mismatch: defined={defined_names - dispatch_names}, "
            f"dispatch={dispatch_names - defined_names}"
        )

    def test_tool_schemas_are_valid(self):
        """Each tool must have type, name, description, and parameters."""
        for tool in TOOL_DEFINITIONS:
            assert tool["type"] == "function"
            assert "name" in tool
            assert "description" in tool
            assert "parameters" in tool
            assert tool["parameters"]["type"] == "object"

    def test_tool_names_are_snake_case(self):
        """Tool names should be snake_case."""
        for tool in TOOL_DEFINITIONS:
            name = tool["name"]
            assert name == name.lower(), f"Tool name '{name}' is not lowercase"
            assert " " not in name, f"Tool name '{name}' contains spaces"
