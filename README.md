# Commervia - Claude Code Agent Teams for B2B Content

**100% Buyer-Focused Social Media Content System**

This project uses **Claude Code's Agent Teams** feature to create buyer-centric social media content for Commervia's B2B platform.

---

## 🎯 What This System Does

Creates **international buyer-focused** content for 5 platforms (LinkedIn, X, Facebook, Instagram, Reddit) through collaborative AI agents.

### Key Features
- ✅ **100% Buyer Focus** - All content targets international buyers, not sellers
- ✅ **5 Specialized Agents** - Each with specific expertise (research, strategy, writing, optimization, quality control)
- ✅ **Multi-Platform** - LinkedIn, X, Facebook, Instagram, Reddit optimization
- ✅ **Agent Teams** - Agents work together autonomously
- ✅ **No Code Required** - Terminal commands only

---

## 📁 Project Structure

```
commervia-project/
├── .claude/
│   ├── settings.json                 # Enables Agent Teams
│   ├── docs/                         # Context documents (agents read these)
│   │   ├── COMMERVIA.md             # Product, brand, messaging
│   │   ├── COMPETITORS.md           # 7 competitor analysis
│   │   └── BUYER_PERSONAS.md        # International buyer insights
│   └── skills/                       # Agent definitions (SKILL.md files)
│       ├── researcher/SKILL.md      # Research Agent
│       ├── strategist/SKILL.md      # Strategy Agent
│       ├── content-writer/SKILL.md  # Content Writer
│       ├── platform-optimizer/SKILL.md # Platform Optimizer
│       └── devils-advocate/SKILL.md # Quality Control
├── outputs/                          # Generated content saved here
└── README.md                         # This file
```

---

## 🤖 The 5 Agents

### 1. **Researcher** - Global B2B Trade Analyst
**Role:** Research buyer trends, competitor strategies, Reddit/forum insights

**Responsibilities:**
- Global buyer trends (China diversification, verification demand, zero commission interest)
- 7 competitor social media analysis (Alibaba, IndiaMART, EC21, TradeKey, Global Sources, Made-in-China, ThomasNet)
- Reddit & forum analysis (r/Entrepreneur, r/importexport, r/Sourcing, Quora)
- Turkish export data and opportunities
- Viral content pattern detection

**Output:** Research report with buyer insights and content opportunities

---

### 2. **Strategist** - Buyer-Focused Content Strategist
**Role:** Transform research into 8-12 monthly content themes

**Responsibilities:**
- Create buyer-centric content themes (verification, cost savings, Turkish quality, education)
- Platform distribution strategy (LinkedIn 40%, X 30%, Instagram 15%, Facebook 10%, Reddit 5%)
- Weekly content calendar
- Regional buyer targeting (Europe, Americas, Middle East, Africa, Russia/CIS)

**Output:** Monthly content strategy with themes and distribution plan

---

### 3. **Content Writer** - B2B Copywriter
**Role:** Create base content drafts for each theme

**Responsibilities:**
- Buyer-focused copywriting (Daniel persona and regional buyers)
- Trust-building narratives
- Data-driven content (commission comparisons, Turkish export stats)
- Soft CTAs appropriate for B2B

**Output:** Base content draft (hook, main message, details, CTA)

---

### 4. **Platform Optimizer** - Multi-Platform Specialist
**Role:** Optimize base content for 5 platforms

**Responsibilities:**
- **LinkedIn:** Professional, 150-300 words, 3-5 hashtags, data-driven
- **X:** <280 chars or thread, punchy, 2-3 hashtags
- **Facebook:** Conversational, 100-200 words, community-friendly
- **Instagram:** Visual-first, 20-30 hashtags, carousel/reel suggestions
- **Reddit:** Authentic, long-form, ZERO promotion, value-first

**Output:** 5 platform-optimized versions with timing, hashtags, visual suggestions

---

### 5. **Devil's Advocate** - Quality Control
**Role:** Critique content and ensure quality

**Responsibilities:**
- Brand voice alignment check
- Buyer appropriateness validation
- Data accuracy verification
- Risk assessment (legal, brand, trust)
- Platform-specific quality control (especially Reddit authenticity)

**Output:** Critique report with approval status and improvement suggestions

---

## 🚀 How to Use (Terminal Commands)

### Prerequisites

1. **Enable Agent Teams:**
   ```bash
   # Already enabled in .claude/settings.json
   # Verify with:
   cat .claude/settings.json
   # Should see: "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
   ```

2. **Familiarize with context:**
   ```bash
   # Read the context documents
   cat .claude/docs/COMMERVIA.md
   cat .claude/docs/COMPETITORS.md
   cat .claude/docs/BUYER_PERSONAS.md
   ```

---

### Workflow 1: Monthly Content Strategy

**Goal:** Generate monthly content strategy with 8-12 buyer-focused themes

**Command:**
```bash
# In your terminal, say to Claude:
"Create a monthly content strategy for Commervia using the agent teams:

1. **Researcher**: Research global buyer trends, analyze 7 competitors' social media (Alibaba, IndiaMART, EC21, TradeKey, Global Sources, Made-in-China, ThomasNet), explore Reddit/forums (r/Entrepreneur, r/importexport, r/Sourcing), and identify buyer pain points.

2. **Strategist**: Use Researcher's findings to create 8-12 buyer-focused content themes (100% buyer-centric - verification, cost savings, Turkish quality, education). Include platform distribution strategy.

Save final strategy to outputs/monthly-strategy-[month].md"
```

**What happens:**
- Researcher agent launches, does web research, analyzes competitors, reads Reddit
- Strategist agent receives research, creates content themes
- Output saved to `outputs/` folder

**Duration:** ~5-10 minutes (agents work autonomously)

---

### Workflow 2: Individual Content Creation

**Goal:** Create content for one theme across 5 platforms

**Command:**
```bash
# In your terminal, say to Claude:
"Create content for theme '[Theme Title]' targeting [European/US/Global] buyers:

1. **Content Writer**: Write base content addressing [buyer pain point]. Use Daniel persona if European buyers. Include data from .claude/docs/ and soft CTA.

2. **Platform Optimizer**: Optimize for all 5 platforms (LinkedIn, X, Facebook, Instagram, Reddit). Be specific with hashtags, timing, and visual suggestions.

3. **Devil's Advocate**: Critique all 5 versions. Check brand voice, buyer appropriateness, data accuracy, and especially Reddit authenticity.

Save final content to outputs/content-[theme-name].md"
```

**What happens:**
- Content Writer creates base draft
- Platform Optimizer creates 5 versions
- Devil's Advocate critiques and suggests improvements
- Output saved to `outputs/` folder

**Duration:** ~3-5 minutes

---

### Workflow 3: Full Content Package (Strategy + Content)

**Goal:** Generate full month of content (strategy + all content pieces)

**Command:**
```bash
# In your terminal, say to Claude:
"Create complete monthly content package for Commervia:

1. **Researcher**: Full research (trends, competitors, Reddit, Turkish exports)
2. **Strategist**: 8-12 buyer-focused themes with weekly calendar
3. For each theme:
   - **Content Writer**: Base content
   - **Platform Optimizer**: 5 platform versions
   - **Devil's Advocate**: Quality check

Save everything to outputs/march-2026/ folder with organized structure."
```

**Duration:** ~20-30 minutes (full automation)

---

## 📝 Example Commands

### Quick Research on Specific Topic

```bash
"Researcher: Analyze what buyers are saying about Alibaba commission costs on Reddit (r/Entrepreneur, r/importexport, r/Sourcing). Find specific pain points and quotes. Save to outputs/alibaba-commission-research.md"
```

### Competitor Analysis

```bash
"Researcher: Deep dive into Alibaba's LinkedIn strategy for the past 30 days. What content themes do they use? What's their engagement like? What gaps exist? Save findings to outputs/alibaba-linkedin-analysis.md"
```

### Single Platform Content

```bash
"Create LinkedIn-only content about Turkish furniture manufacturing quality for European buyers. Use full team (Writer → Optimizer → Devil's Advocate) but only optimize for LinkedIn. Save to outputs/linkedin-furniture-quality.md"
```

### Reddit-Specific Content (Extra Care)

```bash
"Create Reddit post for r/importexport about finding reliable Turkish suppliers. CRITICAL: Zero promotion, authentic buyer experience, value-first approach. Use Devil's Advocate to ensure it passes Reddit authenticity test. Save to outputs/reddit-turkish-suppliers.md"
```

---

## 💡 Best Practices

### 1. Be Specific in Commands
**Bad:** "Create content about buyers"
**Good:** "Create content about verification process for European buyers worried about supplier reliability. Use Daniel persona."

### 2. Reference Context Docs
Agents automatically read `.claude/docs/` but you can emphasize:
```bash
"Researcher: Use .claude/docs/BUYER_PERSONAS.md to understand European buyer pain points deeply before researching."
```

### 3. Iterate Based on Output
If first output isn't perfect:
```bash
"Devil's Advocate found the Reddit version too promotional. Content Writer: Revise to be more authentic and value-first, less about Commervia. Save revised version."
```

### 4. Use Themes from Strategy
After creating monthly strategy:
```bash
"Use Theme 3 from outputs/monthly-strategy-march.md to create content. Content Writer: Reference that theme's buyer pain point and key messages."
```

---

## 📊 Understanding Outputs

### Research Report Structure
```markdown
# Global Buyer Research Report

## 1. Buyer Trend Insights
[Diversification, transparency demand, etc.]

## 2. Competitor Analysis
[LinkedIn/X analysis for all 7 competitors]

## 3. Reddit & Forum Insights
[Pain points, trending topics, opportunities]

## 4. Content Opportunities
[Top themes to pursue]
```

### Content Strategy Structure
```markdown
# Monthly Content Strategy

## Theme 1: [Title]
- Target Audience: [Buyer segment]
- Pain Point: [Problem addressed]
- Platforms: [LinkedIn, X, etc.]
- Weekly Distribution: [W1: 2, W2: 1...]

[Repeat for 8-12 themes]

## Platform Strategy
[Distribution percentages and timing]
```

### Platform-Optimized Content
```markdown
# Content: [Theme]

## LinkedIn Version
[Professional 200-word post]
Hashtags: [3-5]
Timing: Tuesday 10am
Visual: [Specific suggestion]

## X Version
[<280 char tweet or thread]

## Facebook Version
[Community-friendly post]

## Instagram Version
[Visual-first with 20-30 hashtags]

## Reddit Version
[Long-form, authentic, zero promotion]
```

---

## ⚠️ Important Notes

### Reddit Special Care
**CRITICAL:** Reddit hates marketing. The Devil's Advocate will be extra strict here.

**Good Reddit Content:**
- Authentic buyer experience
- Educational value-first
- No Commervia promotion
- Real problem-solving

**Bad Reddit Content (Will Get Downvoted/Banned):**
- "Check out this platform!"
- Marketing language
- Direct CTAs
- Anything that sounds like an ad

### Agent Collaboration
Agents don't need to be explicitly chained in every command. You can say:
```bash
"Create content with the team"
```

Claude Code will automatically:
1. Run Content Writer
2. Pass output to Platform Optimizer
3. Pass all versions to Devil's Advocate
4. Compile final output

### Buyer Focus Reminder
**100% buyer focus** means:
- ❌ NO content about how great Commervia is for sellers
- ❌ NO Turkish manufacturer success stories (from seller perspective)
- ✅ YES content about buyer benefits
- ✅ YES buyer success stories (Daniel finding good suppliers)

---

## 🎯 Content Themes Reference

Based on research and buyer personas, prioritize these themes:

**High Priority (Buyer Pain Points):**
1. Supplier verification and trust-building
2. Zero commission = better pricing for buyers
3. Turkish quality standards and certifications
4. Geographic advantage (fast shipping to Europe)
5. Import procedures and educational guides

**Medium Priority:**
6. Turkey as China alternative (diversification)
7. Regional buyer content (US, Middle East, Africa)
8. Sector-specific deep dives (furniture, textiles, machinery)

**Low Priority (Use sparingly):**
9. Platform updates and features
10. General B2B trade trends

---

## 📚 Additional Resources

### Context Documents
- **COMMERVIA.md** - Product, brand, messaging guidelines
- **COMPETITORS.md** - 7 competitor analysis for positioning
- **BUYER_PERSONAS.md** - Deep buyer insights (Daniel + regional)

### Agent Skills
- **researcher/SKILL.md** - Research methodology and focus areas
- **strategist/SKILL.md** - Strategy framework and theme structure
- **content-writer/SKILL.md** - Writing guidelines and brand voice
- **platform-optimizer/SKILL.md** - Platform-specific best practices
- **devils-advocate/SKILL.md** - Quality criteria and risk assessment

---

## 🔧 Troubleshooting

### "Agent Teams not working"
Check `.claude/settings.json`:
```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

### "Agents not reading context docs"
Explicitly reference in command:
```bash
"Researcher: Before starting, read all 3 docs in .claude/docs/ to understand Commervia positioning."
```

### "Output too generic"
Be more specific in command:
```bash
Instead of: "Create content about buyers"
Use: "Create content about European furniture buyers worried about supplier verification. Address trust deficit pain point. Use Daniel persona."
```

### "Reddit content too promotional"
```bash
"Devil's Advocate: Be EXTRA strict on Reddit version. If it sounds even slightly promotional, reject it. Authenticity is critical."
```

---

## 📈 Success Metrics

Your content is successful if:
- ✅ Addresses specific buyer pain point
- ✅ Highlights Commervia advantages (verification, zero commission, Turkish quality)
- ✅ Includes data and facts (not vague claims)
- ✅ Passes Devil's Advocate quality check
- ✅ Feels native to each platform (especially Reddit authenticity)
- ✅ 100% buyer-centric (no seller focus)

---

## 🤝 Contributing

This is an internal Commervia system. For improvements:
1. Suggest edits to SKILL.md files in `.claude/skills/`
2. Update context docs in `.claude/docs/` as product evolves
3. Share successful prompt patterns for better agent coordination

---

**Version:** 1.0
**Last Updated:** 2026
**Maintained by:** Commervia Team

---

## Quick Start Example

```bash
# 1. Generate monthly strategy
"Create monthly content strategy using Researcher + Strategist. Save to outputs/march-2026-strategy.md"

# 2. Create content for first theme
"Use Theme 1 from outputs/march-2026-strategy.md. Run full content team (Writer → Optimizer → Devil's Advocate). Save to outputs/theme-1-verification.md"

# 3. Review and iterate
# Read outputs/theme-1-verification.md
# If Devil's Advocate suggests changes, ask for revision

# 4. Repeat for remaining themes
```

**That's it!** No code to write, just clear instructions to agents. 🚀
