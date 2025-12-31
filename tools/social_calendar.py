"""Tool 4: Social Media Content Calendar Creator - Plan social media content."""

from .base import console, chat, get_multiline_input, display_result, Prompt

SYSTEM_PROMPT = """You are a social media strategist and content planner.

Platforms: Instagram, TikTok, Twitter/X, LinkedIn, YouTube, Facebook
Content types: Posts, Stories, Reels, Threads, Carousels"""

def run():
    console.print("[bold cyan]📱 Social Media Content Calendar Creator[/bold cyan]")
    console.print("[dim]Plan engaging social media content[/dim]\n")
    
    mode = Prompt.ask(
        "[green]What would you like?[/green]",
        choices=["weekly-calendar", "content-ideas", "campaign-plan", "platform-strategy"],
        default="weekly-calendar"
    )
    
    niche = Prompt.ask("[green]Your niche/topic[/green]")
    platforms = Prompt.ask("[green]Platforms (comma-separated)[/green]", default="Instagram, TikTok")
    
    if mode == "weekly-calendar":
        prompt = f"""Create weekly content calendar:

Niche: {niche}
Platforms: {platforms}

Provide:
1. 📅 WEEKLY CALENDAR
   | Day | Platform | Content Type | Topic | Caption Idea |
   Monday...Sunday

2. 🎯 CONTENT MIX
   - Educational
   - Entertaining
   - Promotional

3. ⏰ POSTING TIMES
   - Best times per platform

4. #️⃣ HASHTAG SETS
   - For each content type

5. 💡 ENGAGEMENT PROMPTS
   - Questions to ask"""

    elif mode == "content-ideas":
        prompt = f"""Generate content ideas:

Niche: {niche}
Platforms: {platforms}

Provide 20 content ideas:

📸 POSTS (5)
📹 REELS/VIDEOS (5)
📖 CAROUSELS (5)
📝 STORIES (5)

For each:
- Topic
- Hook
- Call to action"""

    elif mode == "campaign-plan":
        campaign = Prompt.ask("[green]Campaign goal[/green]")
        
        prompt = f"""Create campaign plan:

Niche: {niche}
Campaign: {campaign}

1. 🎯 CAMPAIGN STRATEGY
2. 📅 TIMELINE (4 weeks)
3. 📱 CONTENT PER PLATFORM
4. 📊 METRICS TO TRACK"""

    else:  # platform-strategy
        prompt = f"""Platform-specific strategy:

Niche: {niche}
Platforms: {platforms}

For each platform:
1. 📊 BEST CONTENT TYPES
2. ⏰ OPTIMAL POSTING
3. 💡 GROWTH TACTICS
4. 📝 CONTENT EXAMPLES"""

    console.print("\n[yellow]Planning content...[/yellow]\n")
    result = chat(prompt, SYSTEM_PROMPT)
    display_result("📱 Content Calendar", result, "cyan")

if __name__ == "__main__":
    run()
