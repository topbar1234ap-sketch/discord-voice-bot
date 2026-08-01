import discord
from discord import app_commands
from discord.ext import commands

from database import is_owner


class VoiceCommands(commands.Cog):

    def __init__(self, bot):
        self.bot = bot

    def get_channel(self, interaction: discord.Interaction):

        if interaction.user.voice is None:
            return None

        return interaction.user.voice.channel


    # ---------------------------
    # LIMIT
    # ---------------------------

    @app_commands.command(
        name="limit",
        description="Изменить лимит комнаты"
    )
    async def limit(
        self,
        interaction: discord.Interaction,
        value: app_commands.Range[int, 0, 99]
    ):

        channel = self.get_channel(interaction)

        if channel is None:
            return await interaction.response.send_message(
                "Вы должны находиться в комнате.",
                ephemeral=True
            )

        if not is_owner(channel.id, interaction.user.id):
            return await interaction.response.send_message(
                "Вы не владелец комнаты.",
                ephemeral=True
            )

        await channel.edit(user_limit=value)

        await interaction.response.send_message(
            f"Лимит установлен: **{value}**"
        )


    # ---------------------------
    # PRIVATE
    # ---------------------------

    @app_commands.command(
        name="private",
        description="Сделать комнату приватной"
    )
    async def private(self, interaction: discord.Interaction):

        channel = self.get_channel(interaction)

        if channel is None:
            return await interaction.response.send_message(
                "Зайдите в комнату.",
                ephemeral=True
            )

        if not is_owner(channel.id, interaction.user.id):
            return await interaction.response.send_message(
                "Вы не владелец.",
                ephemeral=True
            )

        overwrite = channel.overwrites_for(interaction.guild.default_role)
        overwrite.connect = False

        await channel.set_permissions(
            interaction.guild.default_role,
            overwrite=overwrite
        )

        await interaction.response.send_message(
            "🔒 Комната стала приватной."
        )


    # ---------------------------
    # PUBLIC
    # ---------------------------

    @app_commands.command(
        name="public",
        description="Открыть комнату"
    )
    async def public(self, interaction: discord.Interaction):

        channel = self.get_channel(interaction)

        if channel is None:
            return await interaction.response.send_message(
                "Зайдите в комнату.",
                ephemeral=True
            )

        if not is_owner(channel.id, interaction.user.id):
            return await interaction.response.send_message(
                "Вы не владелец.",
                ephemeral=True
            )

        overwrite = channel.overwrites_for(interaction.guild.default_role)
        overwrite.connect = True

        await channel.set_permissions(
            interaction.guild.default_role,
            overwrite=overwrite
        )

        await interaction.response.send_message(
            "🔓 Комната открыта."
        )


    # ---------------------------
    # ADD USER
    # ---------------------------

    @app_commands.command(
        name="add",
        description="Добавить пользователя"
    )
    async def add(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        channel = self.get_channel(interaction)

        if channel is None:
            return await interaction.response.send_message(
                "Зайдите в комнату.",
                ephemeral=True
            )

        if not is_owner(channel.id, interaction.user.id):
            return await interaction.response.send_message(
                "Вы не владелец.",
                ephemeral=True
            )

        await channel.set_permissions(
            member,
            connect=True,
            view_channel=True
        )

        await interaction.response.send_message(
            f"✅ {member.mention} теперь имеет доступ."
        )


    # ---------------------------
    # REMOVE USER
    # ---------------------------

    @app_commands.command(
        name="remove",
        description="Убрать пользователя"
    )
    async def remove(
        self,
        interaction: discord.Interaction,
        member: discord.Member
    ):

        channel = self.get_channel(interaction)

        if channel is None:
            return await interaction.response.send_message(
                "Зайдите в комнату.",
                ephemeral=True
            )

        if not is_owner(channel.id, interaction.user.id):
            return await interaction.response.send_message(
                "Вы не владелец.",
                ephemeral=True
            )

        await channel.set_permissions(
            member,
            overwrite=None
        )

        if member.voice and member.voice.channel == channel:
            await member.move_to(None)

        await interaction.response.send_message(
            f"❌ {member.mention} удалён."
        )


    # ---------------------------
    # RENAME
    # ---------------------------

    @app_commands.command(
        name="rename",
        description="Переименовать комнату"
    )
    async def rename(
        self,
        interaction: discord.Interaction,
        name: str
    ):

        channel = self.get_channel(interaction)

        if channel is None:
            return await interaction.response.send_message(
                "Зайдите в комнату.",
                ephemeral=True
            )

        if not is_owner(channel.id, interaction.user.id):
            return await interaction.response.send_message(
                "Вы не владелец.",
                ephemeral=True
            )

        await channel.edit(name=name)

        await interaction.response.send_message(
            f"Название изменено на **{name}**"
        )


async def setup(bot):
    await bot.add_cog(VoiceCommands(bot))