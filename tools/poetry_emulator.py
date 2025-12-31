"""Tool 12: Poetry Style Emulator - Explore and write different poetry styles."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert poet versed in all styles and forms of poetry."""

def run():
    console.print("[bold cyan]📜 Poetry Style Emulator[/bold cyan]")
    console.print("[dim]Explore and write different poetry styles[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["write-poem", "learn-style", "analyze-poem", "transform-style"],
        default="write-poem"
    )
    
    if mode == "write-poem":
        style = Prompt.ask("[green]Poetry style[/green]",
                          choices=["haiku", "sonnet", "free-verse", "limerick", "villanelle", "other"],
                          default="free-verse")
        topic = Prompt.ask("[green]Topic/theme[/green]")
        
        prompt = f"""Write a {style} about: {topic}

1. 📜 THE POEM
2. 📝 FORM EXPLANATION
3. 🎨 LITERARY DEVICES USED
4. 💭 INTERPRETATION"""

    elif mode == "learn-style":
        style = Prompt.ask("[green]Poetry style to learn[/green]")
        
        prompt = f"""Teach poetry style: {style}

1. 📚 HISTORY & ORIGIN
2. 📐 STRUCTURE/RULES
3. 🎵 RHYTHM & METER
4. 📜 EXAMPLE POEM
5. ✍️ WRITING TIPS"""

    elif mode == "analyze-poem":
        console.print("\n[yellow]Paste the poem:[/yellow]")
        poem = get_multiline_input("Enter poem (type 'END' when done):")
        
        prompt = f"""Analyze this poem:

{poem}

1. 📐 FORM & STRUCTURE
2. 🎨 LITERARY DEVICES
3. 🎵 SOUND & RHYTHM
4. 💭 THEMES & MEANING
5. 🎭 TONE & MOOD"""

    else:  # transform-style
        console.print("\n[yellow]Paste poem to transform:[/yellow]")
        poem = get_multiline_input("Enter poem (type 'END' when done):")
        target = Prompt.ask("[green]Target style[/green]")
        
        prompt = f"""Transform poem to {target} style:

Original:
{poem}

1. 📜 TRANSFORMED POEM
2. 📝 CHANGES MADE"""

    console.print("\n[yellow]Creating...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📜 Poetry", result, "blue")

if __name__ == "__main__":
    run()
