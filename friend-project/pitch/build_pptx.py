# -*- coding: utf-8 -*-
"""Build نَبْضَة pitch deck (16:9, 15 slides)."""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
OUT = ROOT / "nabda-pitch.pptx"

BG = RGBColor(0xF8, 0xF9, 0xFA)
INK = RGBColor(0x33, 0x41, 0x55)
TEAL = RGBColor(0x50, 0xB8, 0xB8)
TEAL_DEEP = RGBColor(0x3A, 0x9A, 0x9A)
CORAL = RGBColor(0xFF, 0x8A, 0x80)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SKY = RGBColor(0xE0, 0xF2, 0xFE)

W = Inches(13.333)
H = Inches(7.5)
MARGIN = Inches(0.7)


def set_run(run, size, bold=False, color=INK):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Arial"


def add_textbox(slide, left, top, width, height, text, size=24, bold=False, color=INK, align=PP_ALIGN.RIGHT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    set_run(run, size, bold, color)
    return box


def fill_slide(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, color):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def try_picture(slide, path, left, top, width=None, height=None):
    path = Path(path)
    if not path.exists():
        return None
    if width and height:
        return slide.shapes.add_picture(str(path), left, top, width=width, height=height)
    if width:
        return slide.shapes.add_picture(str(path), left, top, width=width)
    if height:
        return slide.shapes.add_picture(str(path), left, top, height=height)
    return slide.shapes.add_picture(str(path), left, top)


def blank(prs):
    return prs.slide_layouts[6]


def build():
    prs = Presentation()
    prs.slide_width = W
    prs.slide_height = H
    app = REPO / "brand/assets/app"

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, TEAL_DEEP)
    add_rect(s, 0, 0, W, H, TEAL)
    add_textbox(s, MARGIN, Inches(2.2), W - 2 * MARGIN, Inches(1.4), "نَبْضَة", 66, True, WHITE, PP_ALIGN.CENTER)
    add_textbox(s, MARGIN, Inches(3.6), W - 2 * MARGIN, Inches(0.7), "مدرب مشاعر لطيف للكل", 28, False, WHITE, PP_ALIGN.CENTER)
    add_textbox(s, MARGIN, Inches(5.6), W - 2 * MARGIN, Inches(0.5), "لميا محمد الكبكبي · هاكاثون نمكّن ٢٠٢٦", 16, False, WHITE, PP_ALIGN.CENTER)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(2.6), W - 2 * MARGIN, Inches(2), "لما يرتفع التوتر… يصعب تسمية الشعور", 44, True, INK, PP_ALIGN.CENTER)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    try_picture(s, app / "01-home.png", Inches(0.8), Inches(0.9), height=Inches(5.7))
    add_textbox(s, Inches(6.2), Inches(2.2), Inches(6.2), Inches(1.2), "من نبضة… لاسم شعور", 36, True, INK)
    add_textbox(s, Inches(6.2), Inches(3.5), Inches(6.2), Inches(1.8), "تطبيق عربي يساعد الكبار والأطفال يسمّون الشعور بلطف ويهدّؤون بجملة أو تمرين.", 22, False, INK)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    try_picture(s, app / "02-feelings.png", Inches(7.0), Inches(0.9), height=Inches(5.7))
    add_textbox(s, MARGIN, Inches(2.3), Inches(6), Inches(1.2), "أهل + أطفال معًا", 36, True, INK)
    add_textbox(s, MARGIN, Inches(3.6), Inches(6), Inches(1.8), "نبرة مرحة ودافية — جملة لك وجملة تشرحها لطفلك، بدون حساب.", 22, False, INK)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.7), W - 2 * MARGIN, Inches(0.9), "من توتر غامض… لوضوح لطيف", 34, True, INK)
    add_rect(s, Inches(0.9), Inches(2.2), Inches(5.4), Inches(3.4), WHITE)
    add_textbox(s, Inches(1.2), Inches(2.5), Inches(4.8), Inches(0.5), "قبل", 18, True, TEAL)
    add_textbox(s, Inches(1.2), Inches(3.2), Inches(4.8), Inches(1.8), "نبض مرتفع · شعور بلا اسم · توتر ينتقل للبيت", 22, False, INK)
    add_rect(s, Inches(7.0), Inches(2.2), Inches(5.4), Inches(3.4), TEAL)
    add_textbox(s, Inches(7.3), Inches(2.5), Inches(4.8), Inches(0.5), "بعد", 18, True, CORAL)
    add_textbox(s, Inches(7.3), Inches(3.2), Inches(4.8), Inches(1.8), "شعور مسمّى · جملة جاهزة · نفس أو إيجابية", 22, False, WHITE)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.7), W - 2 * MARGIN, Inches(0.9), "أربع قدرات قرار", 36, True, INK)
    feats = [
        "محاكاة تنبيه الساعة الذكية",
        "عجلة مشاعر + شعور أدق",
        "جملتان: لنفسك / لطفلك",
        "تنفس متحرك أو صندوق إيجابيات",
    ]
    y = Inches(1.9)
    for f in feats:
        add_rect(s, MARGIN, y, W - 2 * MARGIN, Inches(1.0), WHITE)
        add_textbox(s, Inches(1.0), y + Inches(0.25), W - Inches(2.2), Inches(0.6), f, 22, True, INK)
        y += Inches(1.2)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.45), W - 2 * MARGIN, Inches(0.7), "من فكرة… لشاشات شغّالة", 32, True, INK)
    for rel, left in [("01-home.png", Inches(1.2)), ("02-feelings.png", Inches(4.9)), ("03-cards.png", Inches(8.6))]:
        try_picture(s, app / rel, left, Inches(1.4), height=Inches(5.4))

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    try_picture(s, app / "04-breathe.png", Inches(0.8), Inches(0.9), height=Inches(5.7))
    add_textbox(s, Inches(6.2), Inches(2.0), Inches(6.2), Inches(0.9), "تهدئة فورية", 36, True, INK)
    add_textbox(s, Inches(6.2), Inches(3.1), Inches(6.2), Inches(1.4), "دائرة تنفس متحركة، أو صندوق إيجابيات يُحفظ على الجهاز.", 22, False, INK)
    add_textbox(s, Inches(6.2), Inches(4.6), Inches(6.2), Inches(1.2), "مثال: غضب → مُرهق → «هيا نتنفس سوا»", 18, False, TEAL_DEEP)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.55), W - 2 * MARGIN, Inches(0.8), "لطيف وواضح", 36, True, INK)
    colors = [(SKY, "سماء", INK), (TEAL, "هدوء", WHITE), (CORAL, "دفء", WHITE), (BG, "صفاء", INK)]
    x = Inches(0.9)
    for color, name, tc in colors:
        add_rect(s, x, Inches(2.2), Inches(2.7), Inches(3.2), color)
        add_textbox(s, x + Inches(0.2), Inches(4.6), Inches(2.3), Inches(0.5), name, 20, True, tc)
        x += Inches(3.05)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.55), W - 2 * MARGIN, Inches(0.8), "هوية نَبْضَة", 36, True, INK)
    tokens = [(TEAL, "تركواز", "#50B8B8", WHITE), (CORAL, "مرجان", "#FF8A80", WHITE), (SKY, "سماء", "#E0F2FE", INK), (BG, "خلفية", "#F8F9FA", INK)]
    x = Inches(0.9)
    for color, name, hx, tc in tokens:
        add_rect(s, x, Inches(2.0), Inches(2.7), Inches(2.8), color)
        add_textbox(s, x + Inches(0.2), Inches(3.5), Inches(2.3), Inches(0.5), name, 20, True, tc)
        add_textbox(s, x + Inches(0.2), Inches(4.1), Inches(2.3), Inches(0.4), hx, 14, False, tc)
        x += Inches(3.05)
    add_textbox(s, MARGIN, Inches(5.5), W - 2 * MARGIN, Inches(0.6), "Tajawal · شعار قلب بسيط", 20, False, INK)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.45), W - 2 * MARGIN, Inches(0.7), "البراند في الاستخدام", 32, True, INK)
    try_picture(s, app / "03-cards.png", Inches(1.4), Inches(1.3), height=Inches(5.4))
    try_picture(s, app / "04-breathe.png", Inches(5.2), Inches(1.3), height=Inches(5.4))
    try_picture(s, app / "05-positives.png", Inches(9.0), Inches(1.3), height=Inches(5.4))

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.7), W - 2 * MARGIN, Inches(0.9), "للكبار والطفل معًا", 36, True, INK)
    add_rect(s, Inches(0.9), Inches(2.2), Inches(5.4), Inches(3.4), WHITE)
    add_textbox(s, Inches(1.2), Inches(2.5), Inches(4.8), Inches(0.5), "شائع", 18, True, TEAL)
    add_textbox(s, Inches(1.2), Inches(3.2), Inches(4.8), Inches(1.8), "محتوى عام أو نبرة ثقيلة بلا سياق عائلي", 22, False, INK)
    add_rect(s, Inches(7.0), Inches(2.2), Inches(5.4), Inches(3.4), TEAL)
    add_textbox(s, Inches(7.3), Inches(2.5), Inches(4.8), Inches(0.5), "نَبْضَة", 18, True, CORAL)
    add_textbox(s, Inches(7.3), Inches(3.2), Inches(4.8), Inches(1.8), "جملة لك + جملة لطفلك · تهدئة فورية · بدون حساب", 22, False, WHITE)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.6), W - 2 * MARGIN, Inches(0.9), "متى نجح؟ وما الذي يبطّله؟", 32, True, INK)
    add_rect(s, Inches(0.9), Inches(2.0), Inches(5.5), Inches(3.8), WHITE)
    add_textbox(s, Inches(1.2), Inches(2.3), Inches(5), Inches(0.5), "نجاح", 22, True, TEAL_DEEP)
    add_textbox(s, Inches(1.2), Inches(3.0), Inches(5), Inches(2.4), "من تنبيه لجملة في أقل من دقيقة · تنفس واضح · إيجابيات تُحفظ", 18, False, INK)
    add_rect(s, Inches(6.9), Inches(2.0), Inches(5.5), Inches(3.8), WHITE)
    add_textbox(s, Inches(7.2), Inches(2.3), Inches(5), Inches(0.5), "خطر", 22, True, CORAL)
    add_textbox(s, Inches(7.2), Inches(3.0), Inches(5), Inches(2.4), "نبرة طبية · واجهة معقّدة · تجاهل صوت الطفل", 18, False, INK)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.55), W - 2 * MARGIN, Inches(0.8), "بُني خلال الهاكاثون", 36, True, INK)
    days = [
        "١  الفكرة + NOTES",
        "٢  HTML / CSS / JS — التطبيق",
        "٣  Wireframes أبيض/أسود",
        "٤  Brand Hub + الهوية",
        "٥  العرض · HTML + PowerPoint",
    ]
    y = Inches(1.6)
    for d in days:
        add_rect(s, MARGIN, y, W - 2 * MARGIN, Inches(0.9), WHITE)
        add_textbox(s, Inches(1.0), y + Inches(0.2), W - Inches(2.2), Inches(0.55), d, 20, True, INK)
        y += Inches(1.05)

    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, TEAL)
    add_textbox(s, MARGIN, Inches(2.0), W - 2 * MARGIN, Inches(1.2), "نَبْضَة", 60, True, WHITE, PP_ALIGN.CENTER)
    add_textbox(s, MARGIN, Inches(3.3), W - 2 * MARGIN, Inches(0.6), "جرّبي الآن — بدون تثبيت", 26, False, WHITE, PP_ALIGN.CENTER)
    add_textbox(s, MARGIN, Inches(4.3), W - 2 * MARGIN, Inches(0.5), "alkabkabi1.github.io/thalajati/friend-project", 18, True, WHITE, PP_ALIGN.CENTER)
    add_textbox(s, MARGIN, Inches(5.3), W - 2 * MARGIN, Inches(0.4), "لميا محمد الكبكبي", 14, False, WHITE, PP_ALIGN.CENTER)

    prs.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
