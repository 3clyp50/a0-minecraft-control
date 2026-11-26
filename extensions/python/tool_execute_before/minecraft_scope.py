from helpers.extension import Extension
from helpers.errors import RepairableException

class MinecraftScope(Extension):
    async def execute(self, tool_name='', **kwargs):
        if self.agent and self.agent.context.get_data('minecraft_chat_relay'):
            if tool_name not in ('minecraft_control', 'response', 'vision_load'):
                raise RepairableException('In-game @a0 requests use minecraft_control, vision_load, and response. Use the Agent Zero chat or Minecraft canvas for other tools.')
