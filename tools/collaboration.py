"""Tool 15: Creative Collaboration Facilitator - Facilitate creative teamwork."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are an expert in creative teamwork and collaborative art projects."""

def run():
    console.print("[bold cyan]🤝 Creative Collaboration Facilitator[/bold cyan]")
    console.print("[dim]Facilitate effective creative teamwork[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["project-planning", "role-assignment", "brainstorming", "conflict-resolution"],
        default="project-planning"
    )
    
    if mode == "project-planning":
        project = Prompt.ask("[green]Creative project type[/green]")
        team_size = Prompt.ask("[green]Team size[/green]", default="4")
        
        prompt = f"""Plan creative collaboration:

Project: {project}
Team: {team_size} people

1. 📋 PROJECT STRUCTURE
2. 👥 ROLE DEFINITIONS
3. 📅 TIMELINE
4. 🔄 FEEDBACK LOOPS
5. 🛠️ TOOLS TO USE
6. ✅ MILESTONES"""

    elif mode == "role-assignment":
        console.print("\n[yellow]Describe team members and skills:[/yellow]")
        team = get_multiline_input("Enter team info (type 'END' when done):")
        project = Prompt.ask("[green]Project type[/green]")
        
        prompt = f"""Assign creative roles:

Project: {project}
Team: {team}

1. 👤 ROLE ASSIGNMENTS
2. 📋 RESPONSIBILITIES
3. 🤝 COLLABORATION POINTS
4. 💡 MAXIMIZING STRENGTHS"""

    elif mode == "brainstorming":
        topic = Prompt.ask("[green]Brainstorming topic[/green]")
        
        prompt = f"""Facilitate brainstorming for: {topic}

1. 🎯 WARM-UP EXERCISES
2. 💡 BRAINSTORMING TECHNIQUES
3. 📋 IDEA ORGANIZATION
4. ✅ EVALUATION CRITERIA
5. ➡️ NEXT STEPS"""

    else:  # conflict-resolution
        console.print("\n[yellow]Describe the creative conflict:[/yellow]")
        conflict = get_multiline_input("Enter situation (type 'END' when done):")
        
        prompt = f"""Resolve creative conflict:

Situation: {conflict}

1. 🔍 UNDERSTANDING PERSPECTIVES
2. 🤝 FINDING COMMON GROUND
3. 💡 CREATIVE SOLUTIONS
4. 📋 MOVING FORWARD"""

    console.print("\n[yellow]Processing...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("🤝 Collaboration Guide", result, "magenta")

if __name__ == "__main__":
    run()
