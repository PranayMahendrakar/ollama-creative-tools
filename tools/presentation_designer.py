"""Tool 6: Multimedia Presentation Designer - Design engaging multimedia presentations."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert presentation designer combining visuals, audio, and interactivity."""

def run():
    console.print("[bold cyan]🎬 Multimedia Presentation Designer[/bold cyan]")
    console.print("[dim]Design engaging multimedia presentations[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["design-presentation", "multimedia-elements", "interactive-features", "visual-themes"],
        default="design-presentation"
    )
    
    topic = Prompt.ask("[green]Presentation topic[/green]")
    
    if mode == "design-presentation":
        audience = Prompt.ask("[green]Target audience[/green]")
        duration = Prompt.ask("[green]Duration[/green]", default="10 minutes")
        
        prompt = f"""Design multimedia presentation:

Topic: {topic}
Audience: {audience}
Duration: {duration}

1. 🎨 VISUAL DESIGN
   - Color scheme
   - Typography
   - Layout templates

2. 📊 SLIDE STRUCTURE
   For each section:
   - Content
   - Visuals
   - Multimedia elements

3. 🎵 AUDIO ELEMENTS
   - Music suggestions
   - Sound effects

4. 🎬 VIDEO INTEGRATION
   - Where to use video
   - Transitions

5. 🖱️ INTERACTIVITY
   - Engagement points"""

    elif mode == "multimedia-elements":
        prompt = f"""Suggest multimedia elements for: {topic}

1. 📹 VIDEO
   - Types to include
   - Sources

2. 🎵 AUDIO
   - Music mood
   - Sound effects

3. 📊 DATA VISUALIZATION
   - Chart types
   - Animations

4. 🎭 ANIMATIONS
   - Transition styles
   - Motion graphics"""

    elif mode == "interactive-features":
        prompt = f"""Design interactive features for: {topic}

1. 🖱️ CLICK INTERACTIONS
2. ❓ QUIZZES/POLLS
3. 🔗 NAVIGATION
4. 🎮 GAMIFICATION"""

    else:  # visual-themes
        prompt = f"""Create visual themes for: {topic}

Provide 3 themes:
1. 🎨 COLOR PALETTE
2. ✍️ TYPOGRAPHY
3. 📐 LAYOUT STYLE
4. 🖼️ IMAGERY STYLE"""

    console.print("\n[yellow]Designing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎬 Presentation Design", result, "magenta")

if __name__ == "__main__":
    run()
