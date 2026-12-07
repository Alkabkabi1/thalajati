# -*- coding: utf-8 -*-
"""Build ثلاجتي pitch deck as PowerPoint (16:9)."""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
OUT = ROOT / "thalajati-pitch.pptx"

BG = RGBColor(0xF3, 0xF6, 0xF1)
INK = RGBColor(0x1A, 0x2E, 0x22)
LEAF = RGBColor(0x2F, 0x6F, 0x4E)
LEAF_DEEP = RGBColor(0x24, 0x5A, 0x3F)
SAFFRON = RGBColor(0xE0, 0xB8, 0x4A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BUY = RGBColor(0xC4, 0x6B, 0x2B)

W = Inches(13.333)
H = Inches(7.5)
MARGIN = Inches(0.7)


def set_run(run, size, bold=False, color=INK, font_name="Arial"):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font_name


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

    # 1 Hero
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, LEAF_DEEP)
    add_rect(s, 0, 0, W, H, LEAF)
    add_textbox(s, MARGIN, Inches(2.2), W - 2 * MARGIN, Inches(1.4), "ثلاجتي", 66, True, WHITE, PP_ALIGN.CENTER)
    add_textbox(
        s, MARGIN, Inches(3.6), W - 2 * MARGIN, Inches(0.7), "أكل البيت بقرار أوضح", 28, False, WHITE, PP_ALIGN.CENTER
    )
    add_textbox(
        s,
        MARGIN,
        Inches(5.6),
        W - 2 * MARGIN,
        Inches(0.5),
        "نوره محمد الكبكبي · هاكاثون نمكّن ٢٠٢٦",
        16,
        False,
        WHITE,
        PP_ALIGN.CENTER,
    )

    # 2 Problem
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(
        s, MARGIN, Inches(2.6), W - 2 * MARGIN, Inches(2), "كل يوم… وش نطبخ؟", 54, True, INK, PP_ALIGN.CENTER
    )

    # 3 Solution
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    try_picture(s, REPO / "brand/assets/app/01-home.png", Inches(0.8), Inches(0.9), height=Inches(5.7))
    add_textbox(s, Inches(6.2), Inches(2.2), Inches(6.2), Inches(1.2), "من الثلاجة… لقرار أكل", 36, True, INK)
    add_textbox(
        s,
        Inches(6.2),
        Inches(3.5),
        Inches(6.2),
        Inches(1.8),
        "تطبيق عربي يحوّل اللي عندك — أو اقتراحًا عشوائيًا — لوصفات جاهزة.",
        22,
        False,
        INK,
    )

    # 4 Audience
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    try_picture(s, REPO / "images/dish-kabsa.jpg", Inches(7.2), Inches(1.4), width=Inches(5.2), height=Inches(4.6))
    add_textbox(s, MARGIN, Inches(2.3), Inches(6), Inches(1.2), "لمن يطبخ البيت يوميًا", 36, True, INK)
    add_textbox(
        s,
        MARGIN,
        Inches(3.6),
        Inches(6),
        Inches(1.8),
        "يبغى قرارًا سريعًا وقائمة للناقص — بدون حساب وبدون تعقيد.",
        22,
        False,
        INK,
    )

    # 5 Value
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.7), W - 2 * MARGIN, Inches(0.9), "من تردد… إلى طبق واضح", 36, True, INK)
    add_rect(s, Inches(0.9), Inches(2.2), Inches(5.4), Inches(3.4), WHITE)
    add_textbox(s, Inches(1.2), Inches(2.5), Inches(4.8), Inches(0.5), "قبل", 18, True, LEAF)
    add_textbox(
        s, Inches(1.2), Inches(3.2), Inches(4.8), Inches(1.8), "فتح ثلاجة · تردد · تكرار نفس الأكل", 22, False, INK
    )
    add_rect(s, Inches(7.0), Inches(2.2), Inches(5.4), Inches(3.4), LEAF)
    add_textbox(s, Inches(7.3), Inches(2.5), Inches(4.8), Inches(0.5), "بعد", 18, True, SAFFRON)
    add_textbox(
        s,
        Inches(7.3),
        Inches(3.2),
        Inches(4.8),
        Inches(1.8),
        "٣ أسئلة قصيرة · وصفة مناسبة · قائمة شراء إن لزم",
        22,
        False,
        WHITE,
    )

    # 6 Features
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.7), W - 2 * MARGIN, Inches(0.9), "أربع قدرات قرار", 36, True, INK)
    feats = [
        "من الثلاجة → وصفات مطابقة",
        "عشوائي لبكرة بدون تكرار ممل",
        "قائمة شراء للناقص",
        "أضيفي وصفتي → تغذي الكتالوج",
    ]
    y = Inches(1.9)
    for f in feats:
        add_rect(s, MARGIN, y, W - 2 * MARGIN, Inches(1.0), WHITE)
        add_textbox(s, Inches(1.0), y + Inches(0.25), W - Inches(2.2), Inches(0.6), f, 22, True, INK)
        y += Inches(1.2)

    # 7 Screens
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.45), W - 2 * MARGIN, Inches(0.7), "من فكرة… لشاشات شغّالة", 32, True, INK)
    shots = [
        ("brand/assets/app/01-home.png", Inches(1.2)),
        ("brand/assets/app/02-fridge.png", Inches(4.9)),
        ("brand/assets/app/03-results.png", Inches(8.6)),
    ]
    for rel, left in shots:
        try_picture(s, REPO / rel, left, Inches(1.4), height=Inches(5.4))

    # 8 Add recipe
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    try_picture(s, REPO / "brand/assets/app/05-add-recipe.png", Inches(0.8), Inches(0.9), height=Inches(5.7))
    add_textbox(s, Inches(6.2), Inches(2.0), Inches(6.2), Inches(0.9), "أضيفي وصفتي", 36, True, INK)
    add_textbox(
        s,
        Inches(6.2),
        Inches(3.1),
        Inches(6.2),
        Inches(1.4),
        "وصفِتك الشخصية تدخل نفس محرك المطابقة والعشوائي.",
        22,
        False,
        INK,
    )
    add_textbox(
        s,
        Inches(6.2),
        Inches(4.6),
        Inches(6.2),
        Inches(1.2),
        "مثال: «كبسة بيتي» بمكونات معروفة → تظهر في نتائج الثلاجة.",
        18,
        False,
        LEAF,
    )

    # 9 Demo placeholder
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, LEAF_DEEP)
    add_textbox(s, MARGIN, Inches(2.5), W - 2 * MARGIN, Inches(1), "ثلاجتي قيد الاستخدام", 40, True, WHITE, PP_ALIGN.CENTER)
    add_textbox(
        s,
        MARGIN,
        Inches(3.7),
        W - 2 * MARGIN,
        Inches(0.7),
        "مكان تسجيل الشاشة — يُضاف لاحقًا",
        22,
        False,
        WHITE,
        PP_ALIGN.CENTER,
    )
    add_textbox(
        s,
        MARGIN,
        Inches(4.5),
        W - 2 * MARGIN,
        Inches(0.5),
        "المسار: رئيسية → ثلاجة → نتائج",
        16,
        False,
        SAFFRON,
        PP_ALIGN.CENTER,
    )

    # 10 Mood
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.45), W - 2 * MARGIN, Inches(0.7), "واضح ومرتاح", 36, True, INK)
    add_textbox(
        s,
        MARGIN,
        Inches(1.15),
        W - 2 * MARGIN,
        Inches(0.5),
        "دافئ · بيتي · أخضر ورقي · زعفران خفيف",
        18,
        False,
        LEAF_DEEP,
    )
    dishes = [
        "images/dish-kabsa.jpg",
        "images/dish-shakshuka.jpg",
        "images/dish-fattoush.jpg",
        "images/dish-maqluba.jpg",
    ]
    x = Inches(0.9)
    for d in dishes:
        try_picture(s, REPO / d, x, Inches(2.1), width=Inches(2.8), height=Inches(3.8))
        x += Inches(3.05)

    # 11 Brand
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.55), W - 2 * MARGIN, Inches(0.8), "هوية ثلاجتي", 36, True, INK)
    colors = [
        (LEAF, "ورق", "#2F6F4E", WHITE),
        (INK, "حبر", "#1A2E22", WHITE),
        (BG, "خلفية", "#F3F6F1", INK),
        (SAFFRON, "زعفران", "#E0B84A", INK),
    ]
    x = Inches(0.9)
    for color, name, hexcode, text_c in colors:
        add_rect(s, x, Inches(2.0), Inches(2.7), Inches(2.8), color)
        if color == BG:
            # border hint via thin deep rect edge isn't available easily; text only
            pass
        add_textbox(s, x + Inches(0.2), Inches(3.5), Inches(2.3), Inches(0.5), name, 20, True, text_c)
        add_textbox(s, x + Inches(0.2), Inches(4.1), Inches(2.3), Inches(0.4), hexcode, 14, False, text_c)
        x += Inches(3.05)
    add_textbox(
        s,
        MARGIN,
        Inches(5.5),
        W - 2 * MARGIN,
        Inches(0.6),
        "Cairo للعناوين · IBM Plex Sans Arabic للنص",
        20,
        False,
        INK,
    )

    # 12 In use
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.45), W - 2 * MARGIN, Inches(0.7), "البراند في الاستخدام", 32, True, INK)
    try_picture(s, REPO / "brand/assets/app/04-random.png", Inches(1.4), Inches(1.3), height=Inches(5.4))
    try_picture(s, REPO / "brand/assets/app/05-add-recipe.png", Inches(5.2), Inches(1.3), height=Inches(5.4))
    try_picture(
        s, REPO / "images/dish-shakshuka.jpg", Inches(9.2), Inches(1.5), width=Inches(3.2), height=Inches(5.0)
    )

    # 13 Competitive
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.7), W - 2 * MARGIN, Inches(0.9), "قرار من اللي عندك", 36, True, INK)
    add_rect(s, Inches(0.9), Inches(2.2), Inches(5.4), Inches(3.4), WHITE)
    add_textbox(s, Inches(1.2), Inches(2.5), Inches(4.8), Inches(0.5), "شائع", 18, True, LEAF)
    add_textbox(s, Inches(1.2), Inches(3.2), Inches(4.8), Inches(1.8), "كتالوج مفتوح بلا سياق مطبخك", 22, False, INK)
    add_rect(s, Inches(7.0), Inches(2.2), Inches(5.4), Inches(3.4), LEAF)
    add_textbox(s, Inches(7.3), Inches(2.5), Inches(4.8), Inches(0.5), "ثلاجتي", 18, True, SAFFRON)
    add_textbox(
        s,
        Inches(7.3),
        Inches(3.2),
        Inches(4.8),
        Inches(1.8),
        "مطابقة لمكوناتك · لهجة يومية · بدون حساب",
        22,
        False,
        WHITE,
    )

    # 14 Success / risks
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.6), W - 2 * MARGIN, Inches(0.9), "متى نجح؟ وما الذي يبطّله؟", 32, True, INK)
    add_rect(s, Inches(0.9), Inches(2.0), Inches(5.5), Inches(3.8), WHITE)
    add_textbox(s, Inches(1.2), Inches(2.3), Inches(5), Inches(0.5), "نجاح", 22, True, LEAF)
    add_textbox(
        s,
        Inches(1.2),
        Inches(3.0),
        Inches(5),
        Inches(2.4),
        "مسار ثلاجة كامل في أقل من دقيقتين · عشوائي بلا تكرار ممل · قائمة شراء واضحة",
        18,
        False,
        INK,
    )
    add_rect(s, Inches(6.9), Inches(2.0), Inches(5.5), Inches(3.8), WHITE)
    add_textbox(s, Inches(7.2), Inches(2.3), Inches(5), Inches(0.5), "خطر", 22, True, BUY)
    add_textbox(
        s,
        Inches(7.2),
        Inches(3.0),
        Inches(5),
        Inches(2.4),
        "كتالوج ضحل · طلب حساب بلا داعٍ · اقتراحات بعيدة عن المطبخ الحقيقي",
        18,
        False,
        INK,
    )

    # 15 Tools
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, BG)
    add_textbox(s, MARGIN, Inches(0.55), W - 2 * MARGIN, Inches(0.8), "بُني خلال الهاكاثون", 36, True, INK)
    days = [
        "١  Cursor + Claude — الفكرة",
        "٢  HTML / CSS / JS — التطبيق",
        "٣  مطابقة محلية + Supabase اختياري",
        "٤  Brand Hub + طلاء الهوية",
        "٥  العرض · HTML + PowerPoint",
    ]
    y = Inches(1.6)
    for d in days:
        add_rect(s, MARGIN, y, W - 2 * MARGIN, Inches(0.9), WHITE)
        add_textbox(s, Inches(1.0), y + Inches(0.2), W - Inches(2.2), Inches(0.55), d, 20, True, INK)
        y += Inches(1.05)

    # 16 CTA
    s = prs.slides.add_slide(blank(prs))
    fill_slide(s, LEAF)
    add_textbox(s, MARGIN, Inches(2.0), W - 2 * MARGIN, Inches(1.2), "ثلاجتي", 60, True, WHITE, PP_ALIGN.CENTER)
    add_textbox(
        s, MARGIN, Inches(3.3), W - 2 * MARGIN, Inches(0.6), "جرّبي الآن — بدون تثبيت", 26, False, WHITE, PP_ALIGN.CENTER
    )
    add_textbox(
        s,
        MARGIN,
        Inches(4.3),
        W - 2 * MARGIN,
        Inches(0.5),
        "alkabkabi1.github.io/thalajati",
        22,
        True,
        SAFFRON,
        PP_ALIGN.CENTER,
    )
    add_textbox(
        s,
        MARGIN,
        Inches(5.3),
        W - 2 * MARGIN,
        Inches(0.4),
        "المستودع: github.com/Alkabkabi1/thalajati",
        14,
        False,
        WHITE,
        PP_ALIGN.CENTER,
    )

    prs.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
