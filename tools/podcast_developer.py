"""Tool 1: Podcast Script Developer - Create engaging podcast scripts."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert podcast producer and scriptwriter.

Elements:
- Hook openings
- Segment structure
- Transitions
- Interview questions
- Call-to-actions
- Show notes"""

def run():
    console.print("[bold cyan]🎙️ Podcast Script Developer[/bold cyan]")
    console.print("[dim]Create engaging podcast scripts[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["full-script", "outline", "interview-questions", "show-notes"],
        default="outline"
    )
    
    if mode == "full-script":
        topic = Prompt.ask("[green]Episode topic[/green]")
        duration = Prompt.ask("[green]Target duration[/green]", 
                             choices=["15 min", "30 min", "45 min", "60 min"],
                             default="30 min")
        style = Prompt.ask("[green]Style[/green]",
                          choices=["solo", "interview", "co-hosted", "narrative"],
                          default="solo")
        
        prompt = f"""Create podcast script:

Topic: {topic}
Duration: {duration}
Style: {style}

Provide:
1. 🎬 INTRO (Hook + Intro)
   [Full script with timing]

2. 📋 SEGMENTS
   For each segment:
   - Timing
   - Key points
   - Transitions

3. 🎯 KEY MOMENTS
   - Quotable lines
   - Engagement points

4. 🎬 OUTRO
   - Wrap-up
   - Call to action

5. 📝 SHOW NOTES
   - Summary
   - Links mentioned"""

    elif mode == "outline":
        topic = Prompt.ask("[green]Episode topic[/green]")
        
        prompt = f"""Create podcast outline for: {topic}

1. 📋 EPISODE STRUCTURE
   - Hook
   - Intro
   - Segments
   - Outro

2. ⏱️ TIMING
   - Time per segment

3. 🎯 KEY POINTS
   - Per segment

4. 💡 ENGAGEMENT
   - Questions to pose
   - Stories to tell"""

    elif mode == "interview-questions":
        guest = Prompt.ask("[green]Guest and their expertise[/green]")
        
        prompt = f"""Create interview questions for: {guest}

1. 🎬 OPENING
   - Icebreaker
   - Background

2. 🔍 DEEP DIVE
   - Core topic questions
   - Follow-ups

3. 💡 UNIQUE ANGLES
   - Unexpected questions

4. 🎯 CLOSING
   - Rapid fire
   - Final thoughts"""

    else:  # show-notes
        console.print("\n[yellow]Describe the episode:[/yellow]")
        episode = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Create show notes:

Episode: {episode}

1. 📝 SUMMARY
2. ⏱️ TIMESTAMPS
3. 🔗 RESOURCES
4. 📢 QUOTES
5. 🏷️ KEYWORDS"""

    console.print("\n[yellow]Creating...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎙️ Podcast Script", result, "magenta")

if __name__ == "__main__":
    run()
