"""
PowerPoint Presentation Generator for Pub/Sub Assignment
One slide per agent + demonstration
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    """Generate PowerPoint presentation with focus on each agent"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Color scheme
    TITLE_COLOR = RGBColor(102, 126, 234)
    TEXT_COLOR = RGBColor(51, 51, 51)
    
    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(1))
    title_frame = title_box.text_frame
    title = title_frame.add_paragraph()
    title.text = "Smart Food Delivery System"
    title.font.size = Pt(48)
    title.font.bold = True
    title.font.color.rgb = TITLE_COLOR
    title.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(1), Inches(3.7), Inches(8), Inches(0.7))
    subtitle_frame = subtitle_box.text_frame
    subtitle = subtitle_frame.add_paragraph()
    subtitle.text = "Pub/Sub Architecture with Kafka"
    subtitle.font.size = Pt(24)
    subtitle.font.color.rgb = TEXT_COLOR
    subtitle.alignment = PP_ALIGN.CENTER
    
    author_box = slide.shapes.add_textbox(Inches(1), Inches(5), Inches(8), Inches(0.5))
    author_frame = author_box.text_frame
    author = author_frame.add_paragraph()
    author.text = "Northeastern University - Agentic AI Pub/Sub Assignment"
    author.font.size = Pt(16)
    author.font.color.rgb = TEXT_COLOR
    author.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Agent 1 - Weather Service
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Agent 1: Weather Service"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    agent1_content = [
        "Role: Publisher",
        "",
        "Functionality:",
        "  Generates random weather data",
        "  Publishes to 'weather-updates' topic every 3 seconds",
        "",
        "Published Data:",
        "  City name",
        "  Temperature (Celsius)",
        "  Weather condition (Sunny, Rainy, Snowy, etc.)",
        "  Wind level (1-5)",
        "  Humidity percentage",
        "",
        "Key Characteristic:",
        "  Does not know who subscribes to its messages",
        "  Operates independently of other agents",
        "  Pure publisher pattern"
    ]
    
    for line in agent1_content:
        p = tf.add_paragraph()
        p.text = line
        if line == "":
            p.space_after = Pt(4)
        else:
            p.level = 0 if not line.startswith("  ") else 1
            p.font.size = Pt(20)
            p.font.color.rgb = TEXT_COLOR
            p.space_after = Pt(6)
    
    # Slide 3: Agent 2 - Food Delivery Service
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Agent 2: Food Delivery Service"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    agent2_content = [
        "Role: Consumer + Producer",
        "",
        "Functionality:",
        "  Subscribes to 'weather-updates' topic",
        "  Processes weather data",
        "  Adjusts delivery strategy based on conditions",
        "  Publishes results to 'delivery-updates' topic",
        "",
        "Business Logic:",
        "  Rainy weather: +$3 fee, +15 min delivery time",
        "  Severe weather: +$5 fee, +25 min delivery time",
        "  Normal weather: $5 base fee, 30 min base time",
        "",
        "Key Characteristic:",
        "  Acts as both consumer and producer",
        "  Demonstrates message processing pattern",
        "  Decoupled from weather service"
    ]
    
    for line in agent2_content:
        p = tf.add_paragraph()
        p.text = line
        if line == "":
            p.space_after = Pt(4)
        else:
            p.level = 0 if not line.startswith("  ") else 1
            p.font.size = Pt(20)
            p.font.color.rgb = TEXT_COLOR
            p.space_after = Pt(6)
    
    # Slide 4: Agent 3 - System Monitor
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Agent 3: System Monitor"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    agent3_content = [
        "Role: Consumer (Observer)",
        "",
        "Functionality:",
        "  Subscribes to multiple topics simultaneously",
        "    - weather-updates",
        "    - delivery-updates",
        "  Logs all system messages",
        "  Provides real-time statistics",
        "  Monitors system health",
        "",
        "Monitoring Metrics:",
        "  Total messages processed",
        "  Message distribution by topic",
        "  System health status",
        "",
        "Key Characteristic:",
        "  Pure consumer - does not publish",
        "  Can be added/removed without affecting other agents",
        "  Demonstrates multi-topic subscription"
    ]
    
    for line in agent3_content:
        p = tf.add_paragraph()
        p.text = line
        if line == "":
            p.space_after = Pt(4)
        else:
            p.level = 0 if not line.startswith("  ") else 1
            p.font.size = Pt(20)
            p.font.color.rgb = TEXT_COLOR
            p.space_after = Pt(6)
    
    # Slide 5: SCREENSHOT - All Agents Running
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title = title_frame.add_paragraph()
    title.text = "System Demonstration: All Three Agents Running"
    title.font.size = Pt(32)
    title.font.bold = True
    title.font.color.rgb = TITLE_COLOR
    title.alignment = PP_ALIGN.CENTER
    
    placeholder = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5.5))
    placeholder_frame = placeholder.text_frame
    p = placeholder_frame.add_paragraph()
    p.text = "[INSERT SCREENSHOT HERE]\n\nScreenshot showing all 3 agents running simultaneously"
    p.font.size = Pt(24)
    p.font.color.rgb = RGBColor(150, 150, 150)
    p.alignment = PP_ALIGN.CENTER
    
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.5), Inches(1.5), Inches(9), Inches(5.5)
    )
    shape.fill.background()
    shape.line.color.rgb = RGBColor(200, 200, 200)
    shape.line.width = Pt(3)
    
    # Slide 6: Pub/Sub Architecture Benefits
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Pub/Sub Architecture Benefits"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.clear()
    
    benefits = [
        "Asynchronous Communication",
        "  Publishers don't wait for subscribers",
        "  Non-blocking message flow",
        "",
        "Service Decoupling",
        "  Agents don't know each other's existence",
        "  Publishers unaware of subscribers",
        "  Easy to modify individual agents",
        "",
        "Scalability",
        "  Add new subscribers without changing publishers",
        "  Multiple consumers per topic",
        "  Horizontal scaling capability",
        "",
        "Reliability",
        "  Individual agent failure doesn't affect others",
        "  Message persistence via Kafka",
        "",
        "Technology Used: Python + Apache Kafka"
    ]
    
    for line in benefits:
        p = tf.add_paragraph()
        p.text = line
        if line == "":
            p.space_after = Pt(2)
        else:
            p.level = 0 if not line.startswith("  ") else 1
            p.font.size = Pt(19)
            p.font.color.rgb = TEXT_COLOR
            p.space_after = Pt(6)
    
    # Save presentation
    output_file = "presentation.pptx"
    prs.save(output_file)
    print(f"[SUCCESS] Presentation saved as: {output_file}")
    print(f"Total slides: {len(prs.slides)}")
    print("\nSlide breakdown:")
    print("  Slide 1: Title")
    print("  Slide 2: Agent 1 - Weather Service")
    print("  Slide 3: Agent 2 - Food Delivery Service")
    print("  Slide 4: Agent 3 - System Monitor")
    print("  Slide 5: SCREENSHOT PLACEHOLDER - System Running")
    print("  Slide 6: Pub/Sub Architecture Benefits")
    print("\nTo add screenshot:")
    print("  1. Take screenshot of all 3 agents running")
    print("  2. Open presentation.pptx")
    print("  3. Go to slide 5")
    print("  4. Delete the gray placeholder box")
    print("  5. Insert -> Pictures -> select your screenshot")
    print("  6. Resize to fill the slide")
    return output_file

if __name__ == "__main__":
    try:
        from pptx import Presentation
    except ImportError:
        print("Installing python-pptx...")
        import subprocess
        subprocess.check_call(["pip", "install", "python-pptx"])
        print("Installation complete. Re-run this script.")
    else:
        create_presentation()