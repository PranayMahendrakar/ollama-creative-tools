"""Tool 5: Photo Essay Theme Generator - Create compelling photo essays."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in visual storytelling and photography.

Elements: Theme development, shot lists, narrative arc, visual consistency, captions"""

def run():
    console.print("[bold cyan]📷 Photo Essay Theme Generator[/bold cyan]")
    console.print("[dim]Create compelling photo essay concepts[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["generate-theme", "shot-list", "narrative-structure", "caption-writing"],
        default="generate-theme"
    )
    
    if mode == "generate-theme":
        subject = Prompt.ask("[green]Subject area or interest[/green]")
        
        prompt = f"""Generate photo essay themes for: {subject}

Provide 5 unique themes:

For each:
1. 📷 THEME TITLE
2. 💡 CONCEPT
3. 🎯 VISUAL APPROACH
4. 📝 KEY SHOTS (5-7)
5. 💭 EMOTIONAL IMPACT"""

    elif mode == "shot-list":
        theme = Prompt.ask("[green]Photo essay theme[/green]")
        num_photos = Prompt.ask("[green]Number of photos[/green]", default="10")
        
        prompt = f"""Create shot list:

Theme: {theme}
Photos: {num_photos}

For each shot:
1. 📷 SHOT DESCRIPTION
2. 🎯 PURPOSE IN STORY
3. 📐 COMPOSITION TIPS
4. 💡 TECHNICAL NOTES"""

    elif mode == "narrative-structure":
        theme = Prompt.ask("[green]Photo essay theme[/green]")
        
        prompt = f"""Create narrative structure:

Theme: {theme}

1. 🎬 OPENING IMAGE
2. 📈 RISING ACTION (shots)
3. 🎯 CLIMAX IMAGE
4. 📉 RESOLUTION
5. 🔗 VISUAL THREAD"""

    else:  # caption-writing
        console.print("\n[yellow]Describe the photo:[/yellow]")
        photo = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Write captions for photo:

Photo: {photo}

Provide:
1. 📝 INFORMATIVE CAPTION
2. 🎭 EMOTIONAL CAPTION
3. 💭 REFLECTIVE CAPTION
4. ✍️ POETIC CAPTION"""

    console.print("\n[yellow]Creating...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📷 Photo Essay", result, "yellow")

if __name__ == "__main__":
    run()
