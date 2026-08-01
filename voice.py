import discord

from config import CREATE_CHANNEL_ID, CATEGORY_ID
from database import add_owner, remove_owner, get_owner


class VoiceManager:

    def __init__(self, bot):
        self.bot = bot

    async def member_join(self, member: discord.Member):

        guild = member.guild

        category = guild.get_channel(CATEGORY_ID)

        overwrites = {
            guild.default_role: discord.PermissionOverwrite(
                connect=True,
                view_channel=True
            ),

            member: discord.PermissionOverwrite(
                manage_channels=True,
                move_members=True,
                connect=True,
                speak=True
            )
        }

        channel = await guild.create_voice_channel(
            name=f"🔊 {member.display_name}",
            category=category,
            overwrites=overwrites
        )

        add_owner(channel.id, member.id)

        await member.move_to(channel)

    async def delete_if_empty(self, channel):

        if channel is None:
            return

        if channel.id == CREATE_CHANNEL_ID:
            return

        if get_owner(channel.id) is None:
            return

        if len(channel.members) == 0:
            remove_owner(channel.id)
            await channel.delete(reason="Пустая временная комната")

    async def on_voice_update(self, member, before, after):

        if after.channel:

            if after.channel.id == CREATE_CHANNEL_ID:
                await self.member_join(member)

        if before.channel:
            await self.delete_if_empty(before.channel)