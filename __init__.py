"""Data: drop in a table and Hermes finds the story, chart by chart.

The Desktop page (desktop/plugin.js) is the report. This package lets the agent work with it from
any chat:

- ``data_list`` / ``data_read``: read the person's reports (the page shares a copy while chat
  access is on; it starts off, and the person turns it on under Settings > Chats can read my
  reports);
- ``data_propose``: send charts to a report. They wait on the page until the person accepts or
  skips each one, and the page works out every number itself from the person's rows;
- ``data_create``: open a new report from a table gathered in the chat;
- the ``data:reports`` skill: how to work with a person's data without overstepping.
"""

from __future__ import annotations

from hermes_sdk import Plugin, SetupContext

from .store import use_data_dir
from .tools import declare_tools

plugin = Plugin()
declare_tools(plugin)
plugin.skill(
    "reports",
    "skills/reports/SKILL.md",
    description="Work with the person's Hermes Data reports from a chat: read a report and its table, "
                "answer questions about the numbers, start a new report from a table you gathered, and "
                "propose charts for them to review.",
)


@plugin.setup
def _setup(ctx: SetupContext) -> None:
    use_data_dir(ctx.services.data_dir)
