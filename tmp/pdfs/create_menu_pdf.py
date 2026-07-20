from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, Frame, HRFlowable, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output" / "pdf" / "sringeri-cafe-menu.pdf"

INK = colors.HexColor("#173B2A")
GOLD = colors.HexColor("#D3A653")
PAPER = colors.HexColor("#FFF9EE")
TEXT = colors.HexColor("#273A30")
MUTED = colors.HexColor("#68796D")
LINE = colors.HexColor("#D8C8AA")

MENU = [
    ("FILTER COFFEE & CHAI", "Freshly brewed, gently spiced, and made to linger over.", [
        ("Allam Chai", "Warming ginger tea, slowly steeped.", "Rs. 30"),
        ("Jaggery Coffee", "Filter brew sweetened with unrefined jaggery.", "Rs. 40"),
        ("Filter Coffee", "South Indian decoction with milk and froth.", "Rs. 50"),
        ("Lemon Chai", "Bright, aromatic tea with a gentle citrus lift.", "Rs. 40"),
    ]),
    ("BREAKFAST", "South Indian comfort food, served fresh for the table.", [
        ("Thatte Idli", "Large, soft idlis served with chutney and sambar.", "Rs. 60"),
        ("Masala Dosa", "Golden crisp dosa with a warmly spiced potato filling.", "Rs. 80"),
        ("Onion Dosa", "Thin, crisp dosa topped with fresh onion and herbs.", "Rs. 80"),
        ("Uttappam", "Soft, savoury rice pancake finished on the tawa.", "Rs. 90"),
        ("Pudu Idli", "Fluffy steamed idlis with traditional accompaniments.", "Rs. 70"),
        ("Punugulu", "Crisp, golden fritters for dipping into chutney.", "Rs. 60"),
        ("Mysore Bhajji", "Soft-centred, savoury fritters with a gentle spice.", "Rs. 60"),
        ("Vada", "Classic lentil doughnut - crisp outside, tender within.", "Rs. 70"),
        ("Sambar Idli", "Soft idlis resting in a generous, fragrant sambar.", "Rs. 80"),
        ("Sambar Vada", "Crisp vada softened in warm, comforting sambar.", "Rs. 90"),
        ("Upma", "Seasoned semolina with curry leaves and fresh herbs.", "Rs. 60"),
        ("Puri", "Freshly puffed puris, made to order.", "Rs. 70"),
        ("Neer Dosa", "Delicate, lace-like rice crepes with chutney.", "Rs. 80"),
    ]),
    ("TEMPLE-INSPIRED SPECIALS", "Wholesome plates inspired by generous community kitchens.", [
        ("Chakkara Pongal", "Sweet rice, jaggery, ghee, and cardamom in a festive bowl.", "Rs. 100"),
        ("Sambar Rice", "Comforting rice and lentil sambar, warmly seasoned.", "Rs. 120"),
        ("Bisibele Bath", "Hearty Karnataka-style lentil rice with vegetables and spice.", "Rs. 120"),
        ("Vegetable Khichdi", "Gentle one-pot rice and lentils with seasonal vegetables.", "Rs. 140"),
        ("Chapati with Aloo Kurma", "Soft chapatis served with a fragrant potato kurma.", "Rs. 100"),
        ("Jeera Rice with Dal", "Fragrant cumin rice paired with a homely lentil dal.", "Rs. 110"),
        ("Banana Bajji", "Ripe banana fritters, crisp and golden from the pan.", "Rs. 80"),
        ("Ghee Appam", "Soft, sweet appams finished with aromatic ghee.", "Rs. 60"),
        ("Annadanam Meal", "A nourishing traditional meal, served with generosity.", "Rs. 150"),
    ]),
    ("SWEETS", "Traditional comforts, gently sweetened and made for sharing.", [
        ("Kesari Bath", "Warm saffron semolina, delicately sweet and fragrant.", "Rs. 60"),
        ("Rice Payasam", "Slow-cooked rice pudding with milk and gentle sweetness.", "Rs. 80"),
        ("Pal Payasam", "Silky milk payasam, softly scented with cardamom.", "Rs. 90"),
        ("Rava Kesari", "A golden semolina sweet with ghee and warmth.", "Rs. 60"),
        ("Jaggery Sweet Pongal", "Rice, lentils, jaggery, and ghee in a festive bowl.", "Rs. 80"),
        ("Boondi Laddu", "Soft, celebratory laddus made with tiny golden pearls.", "Rs. 40"),
        ("Ksheera", "A traditional, creamy milk sweet made with care.", "Rs. 80"),
        ("Sweet Modakam", "Delicate dumplings with a sweet, comforting centre.", "Rs. 90"),
        ("Poornam Burelu", "Golden lentil-and-jaggery sweets, crisp outside and soft within.", "Rs. 80"),
    ]),
    ("SEASONAL OFFERINGS", "Cooling, festive, and changing with the season.", [
        ("Panakam", "A cooling jaggery drink with spice and a citrus note.", "Rs. 60"),
        ("Mango Lassi", "Ripe mango blended into a thick, creamy yoghurt drink.", "Rs. 100"),
        ("Mini Idli with Ghee & Podi", "Bite-size idlis tossed in fragrant ghee and spice powder.", "Rs. 100"),
        ("Tender Coconut Cold Brew", "Cold brew coffee brightened with tender coconut water.", "Rs. 130"),
        ("Buttermilk with Curry Leaves", "Cool, lightly spiced buttermilk with fresh curry leaves.", "Rs. 100"),
        ("Fresh Watermelon Juice", "Freshly pressed watermelon, bright and refreshing.", "Rs. 100"),
        ("Mango Smoothie", "A velvety seasonal mango blend, served chilled.", "Rs. 140"),
        ("Spiced Filter Coffee", "Classic filter coffee with a warming house spice note.", "Rs. 60"),
        ("Onion Pakoda", "Thin-sliced onion fritters, crisp and golden.", "Rs. 90"),
        ("Vegetable Bajji", "Seasonal vegetables in a light, crisp gram-flour batter.", "Rs. 100"),
        ("Dry Fruit Milk", "Chilled milk blended with nuts, saffron, and cardamom.", "Rs. 130"),
        ("Dry Fruit Laddu", "A wholesome little laddu packed with fruit and nuts.", "Rs. 60"),
    ]),
]


def page_art(canvas, doc):
    canvas.saveState()
    width, height = A4
    if doc.page == 1:
        canvas.setFillColor(INK)
        canvas.rect(0, height - 22 * mm, width, 22 * mm, fill=1, stroke=0)
        canvas.setFillColor(PAPER)
        canvas.setFont("Times-Bold", 18)
        canvas.drawCentredString(width / 2, height - 12 * mm, "SRINGERI CAFE")
        canvas.setFont("Helvetica-Bold", 6.5)
        canvas.setFillColor(GOLD)
        canvas.drawCentredString(width / 2, height - 16.5 * mm, "COFFEE, COMFORT, AND CALM")
    canvas.setStrokeColor(GOLD)
    canvas.setLineWidth(.6)
    canvas.line(20 * mm, 14 * mm, width - 20 * mm, 14 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(20 * mm, 8 * mm, "Made fresh. Served with gratitude.")
    canvas.drawRightString(width - 20 * mm, 8 * mm, f"Page {doc.page}")
    canvas.restoreState()


def make_styles():
    return {
        "cover": ParagraphStyle("cover", fontName="Times-Bold", fontSize=24, leading=28, textColor=INK, alignment=TA_CENTER, spaceAfter=3),
        "tagline": ParagraphStyle("tagline", fontName="Helvetica", fontSize=9, leading=12, textColor=MUTED, alignment=TA_CENTER, spaceAfter=7),
        "category": ParagraphStyle("category", fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=INK, tracking=1.3, spaceAfter=2),
        "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=8.5, leading=11, textColor=MUTED, spaceAfter=9),
        "item": ParagraphStyle("item", fontName="Helvetica", fontSize=8.2, leading=10.8, textColor=TEXT),
        "price": ParagraphStyle("price", fontName="Helvetica-Bold", fontSize=8.2, leading=10, textColor=INK, alignment=TA_RIGHT),
        "closing": ParagraphStyle("closing", fontName="Times-Italic", fontSize=12, leading=16, textColor=INK, alignment=TA_CENTER),
        "brand": ParagraphStyle("brand", fontName="Times-Bold", fontSize=16, leading=18, textColor=PAPER, alignment=TA_CENTER),
        "brand_sub": ParagraphStyle("brand_sub", fontName="Helvetica-Bold", fontSize=6.5, leading=9, textColor=GOLD, alignment=TA_CENTER, tracking=1.1),
    }


def category_flowables(title, subtitle, items, styles):
    body = [Paragraph(title, styles["category"]), Paragraph(subtitle, styles["subtitle"])]
    rows = []
    for name, description, price in items:
        item = Paragraph(f"<b>{name}</b><br/><font color='#68796D'>{description}</font>", styles["item"])
        rows.append([item, Paragraph(price, styles["price"])])
    table = Table(rows, colWidths=[142 * mm, 20 * mm], hAlign="LEFT", repeatRows=0)
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.35, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]))
    body.extend([table, Spacer(1, 7 * mm)])
    return body


def page_brand(styles):
    table = Table(
        [[Paragraph("SRINGERI CAFE", styles["brand"])], [Paragraph("COFFEE, COMFORT, AND CALM", styles["brand_sub"])]],
        colWidths=[162 * mm],
        hAlign="LEFT",
    )
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), INK),
        ("TOPPADDING", (0, 0), (-1, 0), 9),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 0),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 9),
    ]))
    return [table, Spacer(1, 7 * mm)]


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = BaseDocTemplate(
        str(OUT), pagesize=A4, rightMargin=24 * mm, leftMargin=24 * mm,
        topMargin=31 * mm, bottomMargin=22 * mm, title="Sringeri Cafe Menu",
        author="Sringeri Cafe",
    )
    doc.addPageTemplates([
        PageTemplate(
            id="menu",
            frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="menu-frame")],
            onPageEnd=page_art,
        )
    ])
    styles = make_styles()
    story = [Spacer(1, 1 * mm), Paragraph("SRINGERI CAFE", styles["cover"]), Paragraph("A pause inspired by Sringeri", styles["tagline"]), HRFlowable(width="100%", thickness=.8, color=GOLD, spaceAfter=5 * mm)]
    story.extend(category_flowables(*MENU[0], styles))
    story.extend(category_flowables(*MENU[1], styles))
    story.append(PageBreak())
    story.extend(page_brand(styles))
    story.extend(category_flowables(*MENU[2], styles))
    story.extend(category_flowables(*MENU[3], styles))
    story.extend(page_brand(styles))
    story.extend(category_flowables(*MENU[4], styles))
    story.append(Spacer(1, 8 * mm))
    story.append(HRFlowable(width="100%", thickness=.8, color=GOLD, spaceAfter=6 * mm))
    story.append(Paragraph("Come as you are. Leave a little lighter.", styles["closing"]))
    doc.build(story)
    print(OUT)


if __name__ == "__main__":
    main()
