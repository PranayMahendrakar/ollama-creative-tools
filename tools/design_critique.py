"""Tool 10: Visual Design Critique Assistant - Get design feedback and improvement suggestions."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a professional graphic designer and design critic."""

def run():
    console.print("[bold cyan]🎨 Visual Design Critique Assistant[/bold cyan]")
    console.print("[dim]Get design feedback and improvement suggestions[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["critique-design", "improve-design", "design-principles", "style-guide"],
        default="critique-design"
    )
    
    if mode == "critique-design":
        console.print("\n[yellow]Describe your design:[/yellow]")
        design = get_multiline_input("Enter description (type 'END' when done):")
        design_type = Prompt.ask("[green]Type[/green]",
                                choices=["logo", "poster", "website", "app", "social-media", "other"],
                                default="other")
        
        prompt = f"""Critique this design:

Type: {design_type}
Description: {design}

1. ✅ STRENGTHS
2. ⚠️ AREAS TO IMPROVE
3. 🎨 COLOR
4. ✍️ TYPOGRAPHY
5. 📐 LAYOUT
6. 🎯 OVERALL EFFECTIVENESS
7. 💡 SPECIFIC SUGGESTIONS"""

    elif mode == "improve-design":
        console.print("\n[yellow]Describe what you're designing:[/yellow]")
        design = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Improve this design:

{design}

1. 🔧 QUICK FIXES
2. 🎨 COLOR IMPROVEMENTS
3. ✍️ TYPOGRAPHY CHANGES
4. 📐 LAYOUT ADJUSTMENTS
5. ✨ ADVANCED ENHANCEMENTS"""

    elif mode == "design-principles":
        prompt = """Explain design principles:

1. ⚖️ BALANCE
2. 🎯 CONTRAST
3. 📍 HIERARCHY
4. 📐 ALIGNMENT
5. 🔄 REPETITION
6. 🎨 COLOR THEORY
7. ✍️ TYPOGRAPHY BASICS"""

    else:  # style-guide
        brand = Prompt.ask("[green]Brand/project name[/green]")
        vibe = Prompt.ask("[green]Desired vibe[/green]")
        
        prompt = f"""Create style guide for: {brand}

Vibe: {vibe}

1. 🎨 COLOR PALETTE
2. ✍️ TYPOGRAPHY
3. 📐 SPACING SYSTEM
4. 🖼️ IMAGERY STYLE
5. 📝 DO'S AND DON'TS"""

    console.print("\n[yellow]Analyzing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎨 Design Critique", result, "magenta")

if __name__ == "__main__":
    run()
