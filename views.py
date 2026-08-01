import discord
from discord.ui import View, Button

from database import is_owner


class ControlPanel(View):

    def __init__(self):
        super().__init__(timeout=None)

    async def check_owner(self, interaction: discord.Interaction):

        if interaction.user.voice is None:
            await interaction.response.send_message(
                "Вы должны находиться в голосовом канале.",
                ephemeral=True
            )
            return None

        channel = interaction.user.voice.channel

        if not is_owner(channel.id, interaction.user.id):
            await interaction.response.send_message(
                "Только владелец комнаты может использовать эти кнопки.",
                ephemeral=True
            )
            return None

        return channel

    @discord.ui.button(label="🔒 Закрыть", style=discord.ButtonStyle.red)
    async def private_button(
        self,
        interaction: discord.Interaction,
        button: Button
    ):
        channel = await self.check_owner(interaction)
        if channel is None:
            return

        overwrite = channel.overwrites_for(interaction.guild.default_role)
        overwrite.connect = False

        await channel.set_permissions(
            interaction.guild.default_role,
            overwrite=overwrite
        )

        await interaction.response.send_message(
            "Комната закрыта.",
            ephemeral=True
        )

    @discord.ui.button(label="🔓 Открыть", style=discord.ButtonStyle.green)
    async def public_button(
        self,
        interaction: discord.Interaction,
        button: Button
    ):
        channel = await self.check_owner(interaction)
        if channel is None:
            return

        overwrite = channel.overwrites_for(interaction.guild.default_role)
        overwrite.connect = True

        await channel.set_permissions(
            interaction.guild.default_role,
            overwrite=overwrite
        )

        await interaction.response.send_message(
            "Комната открыта.",
            ephemeral=True
        )

    @discord.ui.button(label="👥 Лимит 2", style=discord.ButtonStyle.blurple)
    async def limit2(
        self,
        interaction: discord.Interaction,
        button: Button
    ):
        channel = await self.check_owner(interaction)
        if channel is None:
            return

        await channel.edit(user_limit=2)

        await interaction.response.send_message(
            "Лимит установлен: 2",
            ephemeral=True
        )

    @discord.ui.button(label="👥 Лимит 5", style=discord.ButtonStyle.blurple)
    async def limit5(
        self,
        interaction: discord.Interaction,
        button: Button
    ):
        channel = await self.check_owner(interaction)
        if channel is None:
            return

        await channel.edit(user_limit=5)

        await interaction.response.send_message(
            "Лимит установлен: 5",
            ephemeral=True
        )

    @discord.ui.button(label="♾ Без лимита", style=discord.ButtonStyle.gray)
    async def unlimited(
        self,
        interaction: discord.Interaction,
        button: Button
    ):
        channel = await self.check_owner(interaction)
        if channel is None:
            return

        await channel.edit(user_limit=0)

        await interaction.response.send_message(
            "Лимит снят.",
            ephemeral=True
        )