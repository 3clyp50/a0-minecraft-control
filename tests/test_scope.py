from types import SimpleNamespace
import unittest
from helpers.errors import RepairableException
from usr.plugins.minecraft_control.extensions.python.tool_execute_before.minecraft_scope import MinecraftScope

class ScopeTest(unittest.IsolatedAsyncioTestCase):
    async def test_relay_blocks_external_tools_but_allows_game_and_vision(self):
        owner = SimpleNamespace(agent=SimpleNamespace(context=SimpleNamespace(get_data={'minecraft_chat_relay': True}.get)))
        with self.assertRaises(RepairableException):
            await MinecraftScope.execute(owner, tool_name='code_execution_tool')
        for tool in ('minecraft_control', 'vision_load', 'response'):
            await MinecraftScope.execute(owner, tool_name=tool)

    async def test_agent_zero_chat_and_canvas_can_use_web_tools(self):
        for data in ({}, {'minecraft_control': True, 'minecraft_chat_relay': False}):
            owner = SimpleNamespace(agent=SimpleNamespace(context=SimpleNamespace(get_data=data.get)))
            await MinecraftScope.execute(owner, tool_name='search_engine')

if __name__ == '__main__': unittest.main()
