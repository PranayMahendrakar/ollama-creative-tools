"""Tool 14: Student Film Festival Submission Advisor - Prepare festival submissions."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a film festival submission expert and student filmmaker advisor."""

def run():
    console.print("[bold cyan]🎬 Student Film Festival Submission Advisor[/bold cyan]")
    console.print("[dim]Prepare winning festival submissions[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["find-festivals", "prepare-submission", "write-synopsis", "submission-strategy"],
        default="prepare-submission"
    )
    
    if mode == "find-festivals":
        genre = Prompt.ask("[green]Film genre[/green]")
        length = Prompt.ask("[green]Film length[/green]", choices=["short", "feature"], default="short")
        
        prompt = f"""Find festivals for {length} {genre} film:

1. 🎬 FESTIVAL TYPES
   - Student-focused
   - Genre-specific
   - Regional

2. 📋 WHAT TO LOOK FOR
3. 💰 BUDGET CONSIDERATIONS
4. 📅 TYPICAL DEADLINES
5. 💡 SUBMISSION TIPS"""

    elif mode == "prepare-submission":
        console.print("\n[yellow]Describe your film:[/yellow]")
        film = get_multiline_input("Enter description (type 'END' when done):")
        
        prompt = f"""Prepare festival submission:

Film: {film}

1. 📝 SYNOPSIS (short & long)
2. 📋 TECHNICAL SPECS
3. 🎬 DIRECTOR'S STATEMENT
4. 📸 STILL REQUIREMENTS
5. ✅ SUBMISSION CHECKLIST"""

    elif mode == "write-synopsis":
        console.print("\n[yellow]Describe your film's story:[/yellow]")
        story = get_multiline_input("Enter story (type 'END' when done):")
        
        prompt = f"""Write film synopsis:

Story: {story}

1. 📝 ONE-LINE LOGLINE
2. 📄 SHORT SYNOPSIS (50 words)
3. 📖 LONG SYNOPSIS (200 words)
4. 💡 TIPS FOR IMPROVEMENT"""

    else:  # submission-strategy
        prompt = """Festival submission strategy:

1. 📅 TIMELINE PLANNING
2. 💰 BUDGET ALLOCATION
3. 🎯 TARGETING FESTIVALS
4. 📧 FOLLOW-UP
5. 🏆 IF YOU GET IN
6. 😔 HANDLING REJECTION"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🎬 Festival Submission", result, "yellow")

if __name__ == "__main__":
    run()
