# bot.py
# discord.py 2.x
# pip install -U discord.py

import os
import json
import discord
from discord.ext import commands

# =========================
# إعداداتك
# =========================

# الأفضل تحطه في Railway Variables باسم TOKEN
TOKEN = os.getenv("TOKEN", "PUT_TOKEN_HERE")

# روم الرسالة الثابتة (Panel) — تنرسل مرة وحدة فقط
PANEL_CHANNEL_ID = 1471983685703176376

# روم الترحيب (ينرسل لكل عضو جديد)
WELCOME_CHANNEL_ID = 1429240464720134288

# رومات داخل الترحيب
CHAT_CHANNEL_ID = 1471529008100282519
RULES_CHANNEL_ID = 1429240462014943243
SUPPORT_CHANNEL_ID = 1468769718029779146

# روم استقبال التقديمات
APPLICATIONS_CHANNEL_ID = 1471981262351634474

# رتب القبول
STAFF_ROLE_ID = 1471958610526343188  # قبول إدارة السيرفر
KICK_ROLE_ID  = 1429240279948595292  # قبول كيك ستاف

# لون الإمبد (#f1c95e)
EMBED_COLOR = 0xF1C95E

# صورة تركي للامبدات (حط رابطها أو خله فاضي "")
TURKI_IMAGE_URL = ""  # مثال: "https://cdn.discordapp.com/....png"

# روابط السوشال
LINK_TIKTOK = "https://www.tiktok.com/@turkixg0?is_from_webapp=1&sender_device=pc"
LINK_WHATSAPP = "https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i"
LINK_INSTAGRAM = "https://www.instagram.com/turkixg1_b7?igsh=Y3ZlazN4a3B4eG40"
LINK_TWITTER = "https://x.com/turki_m18"
LINK_KICK = "https://kick.com/turkixg1-b7"

# ايموجياتك المخصصة (مكان الايموجيات العادية)
EMOJI_TIKTOK = "<:tiktok:1471977399083077672>"
EMOJI_INSTA  = "<:instagram:1471977324059689062>"
EMOJI_TWIT   = "<:twitter:1471977160884355145>"
EMOJI_WA     = "<:whatsapp:1471977202642845726>"
EMOJI_KICK   = "<:kick:1471977584433823934>"

# ملف لحفظ رسالة البانل (عشان ما يعيد إرسالها)
STATE_FILE = "panel_state.json"

# =========================


def load_state() -> dict:
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_state(data: dict):
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# =========================
# نصوص الصفحات (بدون أي كلمة SHoNgxBoNg)
# =========================

SERVER_RULES_TEXT = (
    "**📜 قوانين السيرفر**\n\n"
    "**1)** احترام جميع الأعضاء واحترام الآراء.\n"
    "**2)** يمنع النشر بأي شكل (سيرفرات/قنوات/حسابات...). المسموح فقط: قنوات تركي وشخص في باور.\n"
    "**3)** يمنع السب والتحريض على المشاكل أو المظاهرات.\n"
    "**4)** يمنع مضايقة الآخرين حتى لو مزاح.\n"
    "**5)** يمنع استخدام (البلوقين) منعًا باتًا، وعقوبته الحظر.\n"
    "**6)** يمنع نشر تحذيرات الإدارة أو محتوى تذاكر الدعم.\n"
    "**7)** عدم إزعاج الإدارة إلا للضرورة.\n"
    "**8)** يمنع المواضيع الخارجة عن الآداب العامة.\n"
    "**9)** يمنع طلب الرتب أو التلميح لها.\n"
    "**10)** يمنع طلب المال أو ما يشابه.\n"
    "**11)** يمنع المواضيع السياسية/الدينية/العرقية/العنصرية.\n"
    "**12)** يمنع اسم/صورة مخالفة لآداب المجتمع.\n"
    "**13)** يمنع الحرق (إلا البثوث).\n"
    "**14)** لكل شات وظيفة — يمنع استخدامه بعكس وظيفته.\n"
    "**15)** يمنع إعطاء حسابك لغيرك.\n"
    "**16)** يمنع البيع والشراء والترويج.\n"
    "**17)** يمنع السبام.\n"
    "**18)** ممنوع تمنشن تركي أو أي ستريمر/صانع محتوى.\n"
    "**19)** يمنع تشفير السب أو الإهانات بأي شكل.\n"
    "**20)** يمنع التدخل بقرارات الإدارة أو التقليل منها.\n"
    "**21)** يمنع انتحال شخصية إداري أو أي رتبة شرفية.\n\n"
    "**📝 ملاحظات**\n"
    f"- إذا عندك مشكلة توجه إلى <#{SUPPORT_CHANNEL_ID}>.\n"
    "- لسنا مسؤولين عن المشاكل الخارجية من سيرفرات أخرى.\n"
    "- لسنا مسؤولين عن من لم يطلع على القوانين."
)

PUBLIC_CHAT_RULES_TEXT = (
    "**🗨️ قوانين الشات العام**\n\n"
    "**1)** الحد المسموح للإيموجيات: **15**.\n"
    "**2)** الحد المسموح للمنشن: **10**.\n"
    "**3)** الحد المسموح للحروف: **350** حرف (الزائد يحذفه البوت).\n"
    "**4)** الحد المسموح للصور حسب حد ديسكورد الطبيعي (حاليًا 10).\n"
    "**5)** مواضيع الحب ممنوعة.\n"
    "**6)** يمنع منشن الإدارة العليا.\n"
    "**7)** يمنع غير العربية/الإنجليزية أو لغة غير مفهومة (يشمل صور/فيديو).\n"
    "**8)** يمنع المواضيع المشكوك فيها (دينية/عرقية..).\n"
    "**9)** يمنع تشويه منظر الشات.\n"
    "**10)** يمنع قول (أهينك) أو مشابه.\n"
    "**11)** يمنع انتحال دور الإدارة أو التحدث باسمها."
)

EVENT_CHAT_RULES_TEXT = (
    "**🎉 قوانين شات الفعاليات**\n\n"
    "**1)** يمنع الاحتجاج أو المظاهرات.\n"
    "**2)** يمنع التحالف بأي شكل.\n"
    "**3)** يمنع الكراهية.\n"
    "**4)** يمنع الحقد الطويل (اللعب للمرح).\n"
    "**5)** يمنع التخريب أو التلميح بعد الإقصاء.\n"
    "**6)** يمنع الإفصاح عن المكان/الدور داخل الفعالية.\n"
    "**7)** يمنع الغش أو المساعدة.\n"
    "**8)** يمنع استغلال الثغرات.\n"
    "**9)** يمنع الاتفاق المسبق خارج إطار الفعالية.\n"
    "**10)** يمنع أي تفاعل يسبب تخريب الفعالية أو التأثير على مجرياتها."
)

NEW_TEXT = (
    "🔰 **New (البداية في السيرفر)**\n\n"
    "هنا تتعرف على أقسام السيرفر والأنظمة والقوانين.\n"
    f"إذا عندك مشكلة/استفسار/شكوى توجه للدعم: <#{SUPPORT_CHANNEL_ID}>.\n"
    "فريق الإدارة بيكون معك داخل التذكرة.\n\n"
    "رحلة سعيدة 🤍"
)

SOCIAL_TEXT = (
    "🌐 **وسائل التواصل الاجتماعي**\n\n"
    "اضغط على أي منصة وبتنقلك مباشرة للحساب الرسمي:\n\n"
    f"{EMOJI_KICK} **[Kick]({LINK_KICK})**\n"
    f"{EMOJI_TWIT} **[Twitter (X)]({LINK_TWITTER})**\n"
    f"{EMOJI_INSTA} **[Instagram]({LINK_INSTAGRAM})**\n"
    f"{EMOJI_WA} **[WhatsApp]({LINK_WHATSAPP})**\n"
    f"{EMOJI_TIKTOK} **[TikTok]({LINK_TIKTOK})**"
)

APPLY_TEXT = (
    "📝 **التقديم**\n\n"
    "اختر نوع التقديم من الأزرار بالأسفل:\n"
    "- 🛡️ إدارة السيرفر\n"
    "- 🎮 كيك ستاف\n\n"
    "**⚠️ ملاحظات**\n"
    "- اختر الرتبة التي تريد التقديم لها.\n"
    "- جاوب بكل مصداقية.\n"
    "- عند القبول سيتم إخبارك، وعند عدم القبول لن يتم التواصل بسبب كثرة التقديمات."
)

STAFF_TERMS = (
    "🛡️ **التقديم على إدارة السيرفر**\n\n"
    "**✅ الشروط**\n"
    "- تفاعلك كتابيًا وصوتيًا يكون جيد وتفاعلك مستمر.\n"
    "- سجلك خالي من المشاكل.\n\n"
    "**⚠️ ملاحظات**\n"
    "- في حال انقبلت بتجيك الرتب الإدارية اللي مقدم لها.\n"
    "- في حال رفضك ما بتجي الرتبة ولا يتم إخبارك.\n"
    "- يمنع طلب القبول من الإدارة (عقوبات).\n"
    "- عدم قبولك أول مرة لا يعني ما تقدر تعيد المحاولة.\n"
    "- تستطيع التقديم بأي وقت إذا كنت تستوفي الشروط."
)

KICK_TERMS = (
    "🎮 **التقديم على كيك ستاف**\n\n"
    "**✅ الشروط**\n"
    "- تفاعلك كتابيًا يكون جيد وتفاعلك مستمر في شات كيك.\n"
    "- سجلك خالي من المشاكل.\n\n"
    "**⚠️ ملاحظات**\n"
    "- في حال انقبلت بتجيك رتبة كيك ستاف.\n"
    "- في حال رفضك ما بتجي الرتبة ولا يتم إخبارك.\n"
    "- يمنع طلب القبول من الإدارة (عقوبات).\n"
    "- عدم قبولك أول مرة لا يعني ما تقدر تعيد المحاولة.\n"
    "- تستطيع التقديم بأي وقت إذا كنت تستوفي الشروط."
)

ACCEPT_DM_STAFF = (
    "🎉 مبروك!\n"
    "تم **قبولك كإداري** في سيرفر **TurkixG1 Community** 🛡️\n\n"
    "سعداء بانضمامك لفريق الإدارة، ونثق أنك بتكون إضافة جميلة.\n"
    "التزم بالقوانين وتعاون مع الفريق لخدمة الأعضاء بأفضل شكل.\n\n"
    "أهلاً وسهلًا بك بيننا 💛"
)

ACCEPT_DM_KICK = (
    "🎉 مبروك!\n"
    "تم **قبولك كـ Kick Staff** في سيرفر **TurkixG1 Community** 🎮\n\n"
    "سعداء بانضمامك، ونتمنى تكون إضافة قوية للفريق.\n"
    "التزم بالقوانين وتعاون مع الإدارة لخدمة المجتمع.\n\n"
    "أهلاً وسهلًا بك 💛"
)

DENY_DM = (
    "👋 أهلًا بك،\n"
    "شكرًا لتقديمك في **TurkixG1 Community**.\n\n"
    "بعد مراجعة طلبك، نعتذر لأنه **لم يتم قبولك هذه المرة**.\n"
    "هذا لا يعني أنك غير مناسب، لكن بسبب كثرة التقديمات والمفاضلة.\n\n"
    "نقدر اهتمامك بالسيرفر، وتقدر تعيد التقديم لاحقًا 🌟"
)


# =========================
# إمبد البانل: فوق ثابت + تحت يتغير
# =========================
def panel_embed(page_title: str, page_body: str) -> discord.Embed:
    e = discord.Embed(
        title="TurkixG1 Community",
        description=(
            "مرحبًا بك 👋\n"
            f"💬 الشات: <#{CHAT_CHANNEL_ID}>\n"
            f"📜 القوانين: <#{RULES_CHANNEL_ID}>\n"
            f"🛠️ الدعم: <#{SUPPORT_CHANNEL_ID}>\n\n"
            "اختر من الأزرار بالأسفل:"
        ),
        color=EMBED_COLOR
    )

    if TURKI_IMAGE_URL:
        e.set_image(url=TURKI_IMAGE_URL)

    # الجزء المتغير (تحت)
    e.add_field(name=page_title, value=page_body, inline=False)
    return e


# =========================
# بوت
# =========================
intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)


# --------- Views / Navigation ---------
class PanelView(discord.ui.View):
    """الأزرار الرئيسية — صفين مثل الصورة (3 + 3)"""
    def __init__(self):
        super().__init__(timeout=None)

    # Row 0 (ثلاثة أزرار)
    @discord.ui.button(label="Server Rules", style=discord.ButtonStyle.danger, emoji="📜",
                       custom_id="panel_rules", row=0)
    async def rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("📜 Server Rules", SERVER_RULES_TEXT)
        await interaction.response.edit_message(embed=embed, view=RulesSubView())

    @discord.ui.button(label="Read Information", style=discord.ButtonStyle.primary, emoji="🗺️",
                       custom_id="panel_info", row=0)
    async def info(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("ℹ️ Read Information", "اختر زر من الأسفل لعرض المحتوى.")
        await interaction.response.edit_message(embed=embed, view=PanelView())

    @discord.ui.button(label="Roles", style=discord.ButtonStyle.secondary, emoji="⭐",
                       custom_id="panel_roles", row=0)
    async def roles(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("⭐ Roles", "قريبًا…")
        await interaction.response.edit_message(embed=embed, view=PanelView())

    # Row 1 (ثلاثة أزرار)
    @discord.ui.button(label="Social Media", style=discord.ButtonStyle.secondary, emoji="🌐",
                       custom_id="panel_social", row=1)
    async def social(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("🌐 Social Media", SOCIAL_TEXT)
        await interaction.response.edit_message(embed=embed, view=PanelView())

    @discord.ui.button(label="New?", style=discord.ButtonStyle.secondary, emoji="🍀",
                       custom_id="panel_new", row=1)
    async def new(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("🍀 New?", NEW_TEXT)
        await interaction.response.edit_message(embed=embed, view=PanelView())

    @discord.ui.button(label="Apply", style=discord.ButtonStyle.success, emoji="📝",
                       custom_id="panel_apply", row=1)
    async def apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("📝 Apply", APPLY_TEXT)
        await interaction.response.edit_message(embed=embed, view=ApplyChooseView())


class RulesSubView(discord.ui.View):
    """تحت القوانين: عام/فعاليات + رجوع"""
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Public Chat Rules", style=discord.ButtonStyle.secondary, custom_id="rules_public")
    async def public_rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("🗨️ Public Chat Rules", PUBLIC_CHAT_RULES_TEXT)
        await interaction.response.edit_message(embed=embed, view=BackToRulesView())

    @discord.ui.button(label="Event Chat Rules", style=discord.ButtonStyle.secondary, custom_id="rules_event")
    async def event_rules(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("🎉 Event Chat Rules", EVENT_CHAT_RULES_TEXT)
        await interaction.response.edit_message(embed=embed, view=BackToRulesView())

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="rules_back_main")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("👋 Welcome", "اضغط زر من الأسفل لعرض المحتوى.")
        await interaction.response.edit_message(embed=embed, view=PanelView())


class BackToRulesView(discord.ui.View):
    """زر رجوع للقوانين العامة"""
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="rules_back")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("📜 Server Rules", SERVER_RULES_TEXT)
        await interaction.response.edit_message(embed=embed, view=RulesSubView())


class ApplyChooseView(discord.ui.View):
    """اختيار نوع التقديم: إدارة / كيك"""
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Staff Apply", style=discord.ButtonStyle.secondary, custom_id="apply_staff")
    async def staff_apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("🛡️ Staff Apply", STAFF_TERMS)
        await interaction.response.edit_message(embed=embed, view=TermsAgreeView(app_type="Staff"))

    @discord.ui.button(label="Kick Apply", style=discord.ButtonStyle.secondary, custom_id="apply_kick")
    async def kick_apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("🎮 Kick Apply", KICK_TERMS)
        await interaction.response.edit_message(embed=embed, view=TermsAgreeView(app_type="Kick"))

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="apply_back")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("👋 Welcome", "اضغط زر من الأسفل لعرض المحتوى.")
        await interaction.response.edit_message(embed=embed, view=PanelView())


class TermsAgreeView(discord.ui.View):
    """نفس أزرار الصورة بالضبط + Back"""
    def __init__(self, app_type: str):
        super().__init__(timeout=None)
        self.app_type = app_type  # "Staff" أو "Kick"

    @discord.ui.button(
        label="I have read and agree to the terms",
        style=discord.ButtonStyle.secondary,
        emoji="📄",
        custom_id="terms_agree"
    )
    async def agree(self, interaction: discord.Interaction, button: discord.ui.Button):
        if self.app_type == "Staff":
            await interaction.response.send_modal(StaffApplicationModal())
        else:
            await interaction.response.send_modal(KickApplicationModal())

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, emoji="⬅️", custom_id="terms_back")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = panel_embed("📝 Apply", APPLY_TEXT)
        await interaction.response.edit_message(embed=embed, view=ApplyChooseView())


# --------- Application Modals ---------
class StaffApplicationModal(discord.ui.Modal, title="Server Staff Application"):
    app_type = discord.ui.TextInput(
        label="نوع التقديم",
        placeholder="إدارة السيرفر",
        default="إدارة السيرفر",
        max_length=40
    )
    name = discord.ui.TextInput(label="Name", placeholder="Enter your name", max_length=60)
    age = discord.ui.TextInput(label="Age", placeholder="Enter your age", max_length=3)
    interaction_duration = discord.ui.TextInput(
        label="Duration of your interaction?",
        placeholder="Enter your interaction time",
        max_length=60
    )
    mic = discord.ui.TextInput(
        label="Do you have interactivity via microphone?",
        placeholder="Yes or No",
        max_length=10
    )
    past_staff = discord.ui.TextInput(
        label="Write names of servers that you was staff on",
        placeholder="Enter the server names here",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=400
    )

    async def on_submit(self, interaction: discord.Interaction):
        await send_application(interaction, app_type="Staff", data={
            "Application Type": str(self.app_type),
            "Name": str(self.name),
            "Age": str(self.age),
            "Interaction Duration": str(self.interaction_duration),
            "Mic": str(self.mic),
            "Past Staff Servers": str(self.past_staff) if self.past_staff.value else "—",
        })


class KickApplicationModal(discord.ui.Modal, title="Kick Staff Application"):
    app_type = discord.ui.TextInput(
        label="نوع التقديم",
        placeholder="كيك ستاف",
        default="كيك ستاف",
        max_length=40
    )
    name_age = discord.ui.TextInput(label="الاسم والعمر؟", placeholder="أدخل اسمك وعمرك", max_length=80)
    know = discord.ui.TextInput(
        label="هل تعرف Turki؟",
        placeholder="كيف تعرفت؟",
        style=discord.TextStyle.paragraph,
        max_length=300
    )
    kick_exp = discord.ui.TextInput(
        label="ما هي معرفتك للكيك؟",
        placeholder="(مثال: خبرة 10/مدة ...)",
        max_length=80
    )
    activity = discord.ui.TextInput(label="مدة تفاعلك؟", placeholder="اكتب مدة تفاعلك", max_length=60)
    admin_exp = discord.ui.TextInput(
        label="هل لديك خبرة في الإدارة؟",
        placeholder="إذا نعم اكتب التفاصيل",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=400
    )

    async def on_submit(self, interaction: discord.Interaction):
        await send_application(interaction, app_type="Kick", data={
            "Application Type": str(self.app_type),
            "Name & Age": str(self.name_age),
            "Know Turki": str(self.know),
            "Kick Knowledge": str(self.kick_exp),
            "Activity Duration": str(self.activity),
            "Admin Experience": str(self.admin_exp) if self.admin_exp.value else "—",
        })


async def send_application(interaction: discord.Interaction, app_type: str, data: dict):
    # هذا الوحيد اللي مخفي (تأكيد للمتقدم) — مقصود
    await interaction.response.send_message("✅ تم استلام طلبك، بالتوفيق!", ephemeral=True)

    channel = interaction.client.get_channel(APPLICATIONS_CHANNEL_ID)
    if not channel:
        return

    lines = [f"**{k}:** {v}" for k, v in data.items()]

    e = discord.Embed(
        title="📩 New Application",
        description="\n".join(lines),
        color=EMBED_COLOR
    )
    e.add_field(name="User", value=f"{interaction.user.mention} (`{interaction.user.id}`)", inline=False)

    view = ReviewView(applicant_id=interaction.user.id, app_type=app_type)
    await channel.send(embed=e, view=view)


class ReviewView(discord.ui.View):
    """أزرار قبول/رفض داخل روم التقديمات + إعطاء رتبة عند القبول"""
    def __init__(self, applicant_id: int, app_type: str):
        super().__init__(timeout=None)
        self.applicant_id = applicant_id
        self.app_type = app_type  # "Staff" أو "Kick"

    @discord.ui.button(label="قبول", style=discord.ButtonStyle.success, emoji="✅", custom_id="app_accept")
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        member = guild.get_member(self.applicant_id) if guild else None

        role_id = STAFF_ROLE_ID if self.app_type == "Staff" else KICK_ROLE_ID
        role = guild.get_role(role_id) if guild else None

        if member and role:
            try:
                await member.add_roles(role, reason=f"Accepted application: {self.app_type}")
            except discord.Forbidden:
                pass

        if member:
            try:
                if self.app_type == "Staff":
                    await member.send(ACCEPT_DM_STAFF)
                else:
                    await member.send(ACCEPT_DM_KICK)
            except discord.Forbidden:
                pass

        if interaction.message and interaction.message.embeds:
            old = interaction.message.embeds[0]
            e2 = discord.Embed.from_dict(old.to_dict())
            e2.add_field(name="✅ القرار", value=f"تم القبول بواسطة {interaction.user.mention}", inline=False)
            await interaction.response.edit_message(embed=e2, view=None)
        else:
            await interaction.response.send_message("✅ تم القبول.", ephemeral=True)

    @discord.ui.button(label="رفض", style=discord.ButtonStyle.danger, emoji="❌", custom_id="app_deny")
    async def deny(self, interaction: discord.Interaction, button: discord.ui.Button):
        guild = interaction.guild
        member = guild.get_member(self.applicant_id) if guild else None

        if member:
            try:
                await member.send(DENY_DM)
            except discord.Forbidden:
                pass

        if interaction.message and interaction.message.embeds:
            old = interaction.message.embeds[0]
            e2 = discord.Embed.from_dict(old.to_dict())
            e2.add_field(name="❌ القرار", value=f"تم الرفض بواسطة {interaction.user.mention}", inline=False)
            await interaction.response.edit_message(embed=e2, view=None)
        else:
            await interaction.response.send_message("❌ تم الرفض.", ephemeral=True)


# =========================
# ترحيب عند دخول عضو جديد (صورة العضو)
# =========================
@bot.event
async def on_member_join(member: discord.Member):
    ch = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if not ch:
        return

    e = discord.Embed(title="👋 Welcome!", color=EMBED_COLOR)
    e.description = (
        f"Welcome {member.mention}!\n\n"
        f"💬 **Say Hi in** <#{CHAT_CHANNEL_ID}>\n"
        f"📜 **Check Rules** <#{RULES_CHANNEL_ID}>\n"
        f"🛠️ **Support in** <#{SUPPORT_CHANNEL_ID}>\n\n"
        "❤️ **استمتع معنا**\n"
        f"Member #{member.guild.member_count}"
    )
    e.set_thumbnail(url=member.display_avatar.url)
    await ch.send(embed=e)


# =========================
# إرسال الرسالة الثابتة مرة وحدة
# =========================
@bot.event
async def on_ready():
    bot.add_view(PanelView())
    bot.add_view(RulesSubView())
    bot.add_view(BackToRulesView())
    bot.add_view(ApplyChooseView())

    state = load_state()
    channel = bot.get_channel(PANEL_CHANNEL_ID)
    if not channel:
        print("Panel channel not found.")
        return

    msg_id = state.get("panel_message_id")

    if msg_id:
        try:
            msg = await channel.fetch_message(msg_id)
            embed = panel_embed("👋 Welcome", "اضغط زر من الأسفل لعرض المحتوى.")
            await msg.edit(embed=embed, view=PanelView())
            print(f"Panel message updated. Logged in as {bot.user}")
            return
        except Exception:
            pass

    embed = panel_embed("👋 Welcome", "اضغط زر من الأسفل لعرض المحتوى.")
    msg = await channel.send(embed=embed, view=PanelView())
    state["panel_message_id"] = msg.id
    save_state(state)

    print(f"Panel message created once. Logged in as {bot.user}")


# =========================
# تشغيل البوت
# =========================
if not TOKEN or TOKEN == "PUT_TOKEN_HERE":
    raise RuntimeError("حط TOKEN في Railway Variables أو داخل TOKEN في الكود.")

bot.run(TOKEN)
