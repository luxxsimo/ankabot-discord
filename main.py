import discord
from discord.ui import Button, View
from discord.ext import commands
import os

# ==================== CONFIG ====================
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_ID = int(os.environ.get("CHANNEL_ID", "1453891729663987775"))
WEBHOOK_KEYWORD = "ARCHMONSTER"  # AnkaBot يضع هذه الكلمة في الرسالة
# ================================================

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


class ArchMonsterView(View):
    def __init__(self, monster_name: str, map_info: str):
        super().__init__(timeout=300)
        self.monster_name = monster_name
        self.map_info = map_info

    @discord.ui.button(label="✅ أمسكته!", style=discord.ButtonStyle.success)
    async def caught(self, interaction: discord.Interaction, button: Button):
        embed = discord.Embed(
            title="🎉 تم الإمساك!",
            description=f"**{interaction.user.name}** أمسك **{self.monster_name}**!",
            color=0x00FF00
        )
        embed.add_field(name="📍 الخريطة", value=self.map_info, inline=False)
        embed.set_footer(text="AnkaBot Monitor")
        await interaction.response.edit_message(embed=embed, view=None)

    @discord.ui.button(label="❌ فاتني", style=discord.ButtonStyle.danger)
    async def missed(self, interaction: discord.Interaction, button: Button):
        embed = discord.Embed(
            title="💨 فاتك!",
            description=f"**{interaction.user.name}** فاته **{self.monster_name}**",
            color=0xFF0000
        )
        embed.add_field(name="📍 الخريطة", value=self.map_info, inline=False)
        embed.set_footer(text="AnkaBot Monitor")
        await interaction.response.edit_message(embed=embed, view=None)


@bot.event
async def on_ready():
    print(f"[BOT] متصل كـ {bot.user} ✅")
    print(f"[BOT] يراقب القناة: {CHANNEL_ID}")


@bot.event
async def on_message(message):
    # تجاهل رسائل البوت نفسه
    if message.author == bot.user:
        return

    # تحقق أن الرسالة في القناة الصحيحة وتحتوي على الكلمة المفتاحية
    if message.channel.id == CHANNEL_ID and WEBHOOK_KEYWORD in message.content.upper():
        try:
            # تحليل الرسالة — الشكل المتوقع:
            # ARCHMONSTER|اسم الوحش|[X, Y]
            parts = message.content.split("|")
            monster_name = parts[1].strip() if len(parts) > 1 else "Unknown"
            map_info = parts[2].strip() if len(parts) > 2 else "Unknown"

            # احذف الرسالة الأصلية
            await message.delete()

            # أرسل embed مع الأزرار
            embed = discord.Embed(
                title="🔴 تم اكتشاف Archmonster!",
                description=f"وُجد **{monster_name}** في الخريطة!",
                color=0xFF6600
            )
            embed.add_field(name="📍 الموقع", value=map_info, inline=False)
            embed.set_footer(text="AnkaBot Monitor • هل أمسكته؟")

            view = ArchMonsterView(monster_name=monster_name, map_info=map_info)
            await message.channel.send(embed=embed, view=view)

        except Exception as e:
            print(f"[ERROR] {e}")

    await bot.process_commands(message)


bot.run(BOT_TOKEN)
