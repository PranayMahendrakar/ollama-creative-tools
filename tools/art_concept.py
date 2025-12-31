"""Tool 13: Digital Art Concept Generator - Generate art concepts and ideas."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a concept artist and digital art director."""

def run():
    console.print("[bold cyan]🖼️ Digital Art Concept Generator[/bold cyan]")
    console.print("[dim]Generate art concepts and creative ideas[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["generate-concept", "style-exploration", "color-palette", "composition"],
        default="generate-concept"
    )
    
    if mode == "generate-concept":
        theme = Prompt.ask("[green]Theme or subject[/green]")
        art_style = Prompt.ask("[green]Art style preference[/green]", default="open")
        
        prompt = f"""Generate art concept:

Theme: {theme}
Style: {art_style}

1. 🎨 CONCEPT DESCRIPTION
2. 🖼️ VISUAL ELEMENTS
3. 🎭 MOOD/ATMOSPHERE
4. 🎨 COLOR SUGGESTIONS
5. 📐 COMPOSITION IDEAS
6. 💡 VARIATIONS"""

    elif mode == "style-exploration":
        subject = Prompt.ask("[green]Subject to draw[/green]")
        
        prompt = f"""Explore art styles for: {subject}

Show how to approach in:
1. 🎨 REALISTIC
2. 🖌️ IMPRESSIONIST
3. 📐 GEOMETRIC
4. ✨ SURREAL
5. 🎌 ANIME/MANGA"""

    elif mode == "color-palette":
        mood = Prompt.ask("[green]Mood or theme[/green]")
        
        prompt = f"""Create color palette for: {mood}

1. 🎨 PRIMARY COLORS
2. 🔗 SECONDARY COLORS
3. ✨ ACCENT COLORS
4. 💡 USAGE TIPS
5. 🖼️ EXAMPLE APPLICATIONS"""

    else:  # composition
        prompt = """Teach art composition:

1. 📐 RULE OF THIRDS
2. 🎯 FOCAL POINTS
3. ➡️ LEADING LINES
4. ⚖️ BALANCE
5. 🔲 FRAMING
6. 🖼️ EXAMPLES"""

    console.print("\n[yellow]Generating...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🖼️ Art Concept", result, "green")

if __name__ == "__main__":
    run()
