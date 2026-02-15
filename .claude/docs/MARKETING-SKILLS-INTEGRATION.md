# Marketing-Skills Plugin Integration

## Overview

The **marketing-skills plugin** is enabled in `.claude/settings.local.json` and provides all agents with access to professional marketing knowledge and best practices.

```json
{
  "enabledPlugins": {
    "marketing-skills@marketingskills": true
  }
}
```

---

## Available Marketing Skills

### 1. **content-strategy**
**What it provides:** Content strategy best practices, content themes, posting frequency

**Used by:**
- **Researcher**: Identifying content opportunities and buyer-centric topics
- **Strategist**: Developing content themes and distribution strategy

**Example usage:**
- Creating monthly content calendars
- Identifying trending content topics
- Planning content mix (educational, promotional, etc.)

---

### 2. **social-content**
**What it provides:** Platform-specific social media knowledge (LinkedIn, X, Facebook, Instagram, Reddit)

**Used by:**
- **Researcher**: Analyzing competitor social media strategies
- **Strategist**: Platform distribution planning
- **Content Writer**: Understanding platform-appropriate styles
- **Platform Optimizer**: Optimizing for each platform's algorithms and culture
- **Devil's Advocate**: Verifying platform best practices

**Example usage:**
- LinkedIn: Professional tone, 150-300 words, 3-5 hashtags, B2B timing
- X: <280 chars, punchy, 2-3 hashtags
- Instagram: Visual-first, 20-30 hashtags, carousel/reel
- Reddit: Authentic, long-form, zero promotion

---

### 3. **competitor-alternatives**
**What it provides:** Competitor analysis methods, competitive positioning strategies

**Used by:**
- **Researcher**: Analyzing 7 competitors (Alibaba, IndiaMART, EC21, TradeKey, Global Sources, Made-in-China, ThomasNet)

**Example usage:**
- Understanding competitor positioning
- Identifying content gaps competitors miss
- Creating fair comparison content
- Finding differentiation opportunities

---

### 4. **copywriting**
**What it provides:** Copywriting techniques, hook writing, CTA creation

**Used by:**
- **Content Writer**: Creating hooks, persuasive messaging, CTAs
- **Platform Optimizer**: Adapting copy to platform constraints

**Example usage:**
- Writing attention-grabbing hooks
- Creating buyer-friendly CTAs (soft sell for B2B)
- Persuasive but trustworthy messaging

---

### 5. **copy-editing**
**What it provides:** Editing best practices, tone consistency, brand voice alignment

**Used by:**
- **Content Writer**: Refining drafts for clarity and impact
- **Devil's Advocate**: Evaluating content quality and brand voice

**Example usage:**
- Checking brand voice consistency
- Ensuring clarity and readability
- Removing jargon or overly corporate language

---

### 6. **marketing-psychology**
**What it provides:** 70+ mental models, persuasion techniques, buyer psychology

**Used by:**
- **Researcher**: Understanding buyer motivations and decision factors
- **Strategist**: Developing themes that tap into buyer psychology
- **Content Writer**: Creating content that resonates with buyer needs
- **Platform Optimizer**: Understanding engagement triggers per platform
- **Devil's Advocate**: Assessing if content properly addresses buyer psychology

**Example usage:**
- Loss aversion (buyers fear bad suppliers)
- Social proof (verified manufacturers, buyer testimonials)
- Authority (Turkish manufacturing quality, CE certifications)
- Scarcity (time-sensitive opportunities, limited spots)

---

### 7. **marketing-ideas**
**What it provides:** 139 different marketing approaches, growth strategies

**Used by:**
- **Strategist**: Creative content approaches and campaign ideas

**Example usage:**
- User-generated content ideas
- Referral program concepts
- Educational content series
- Comparison campaigns

---

## How Agents Use Marketing Skills

### Researcher Agent
**Skills Used:**
- `competitor-alternatives` → Analyze 7 competitors' strategies
- `content-strategy` → Identify buyer-centric content opportunities
- `marketing-psychology` → Understand buyer motivations
- `social-content` → Analyze social media trends

**Example:**
> "Use `competitor-alternatives` to analyze how Alibaba positions itself on LinkedIn. What messaging do they use? What content gaps exist?"

---

### Strategist Agent
**Skills Used:**
- `content-strategy` → Create 8-12 monthly themes and distribution plan
- `marketing-psychology` → Map themes to buyer journey (awareness → consideration → decision)
- `social-content` → Platform-specific distribution (LinkedIn 40%, X 30%, etc.)
- `marketing-ideas` → Creative campaign concepts

**Example:**
> "Use `content-strategy` to develop a balanced content mix: 35% trust-building, 25% cost savings, 25% quality positioning, 15% education."

---

### Content Writer Agent
**Skills Used:**
- `copywriting` → Hook creation, persuasive messaging, CTAs
- `marketing-psychology` → Tap into buyer pain points and motivations
- `social-content` → Understand platform-appropriate styles
- `copy-editing` → Refine tone and brand voice

**Example:**
> "Use `copywriting` to create a hook that addresses buyer trust deficit. Use `marketing-psychology` loss aversion principle."

---

### Platform Optimizer Agent
**Skills Used:**
- `social-content` → Platform-specific optimization (LinkedIn vs Reddit require very different approaches)
- `copywriting` → Adapt messaging to character limits and platform culture
- `marketing-psychology` → Engagement triggers per platform

**Example:**
> "Use `social-content` Reddit best practices: authentic voice, zero promotion, value-first approach. Anything promotional will get downvoted."

---

### Devil's Advocate Agent
**Skills Used:**
- `copy-editing` → Evaluate content quality, tone, brand voice consistency
- `marketing-psychology` → Assess if content addresses buyer psychology correctly
- `social-content` → Verify platform-specific best practices followed

**Example:**
> "Use `copy-editing` to check if tone is 'professional but approachable' per Commervia brand. Use `social-content` to verify Reddit version has zero promotional language."

---

## Agent Command Examples with Marketing Skills

### Research with Specific Skill
```bash
"Researcher: Use the competitor-alternatives skill to analyze Alibaba's LinkedIn strategy for the past 30 days. What content themes do they use? What engagement patterns? What gaps can Commervia exploit? Save to outputs/alibaba-analysis.md"
```

### Strategy with Psychology Focus
```bash
"Strategist: Use marketing-psychology to understand buyer decision-making. What mental models apply to B2B sourcing (loss aversion for bad suppliers, authority for verification, social proof for testimonials)? Create 8-12 themes that tap into these. Save to outputs/psychology-strategy.md"
```

### Content with Copywriting Skill
```bash
"Content Writer: Use copywriting best practices to create LinkedIn content about supplier verification. Hook should use loss aversion (fear of unreliable suppliers), main message should build authority (our verification process), CTA should be soft (educational). Save to outputs/verification-content.md"
```

### Platform Optimization with Social-Content
```bash
"Platform Optimizer: Use social-content skill to optimize for Reddit specifically. Remember: Reddit hates marketing, use authentic voice, value-first approach, zero promotion. Check r/importexport and r/Sourcing rules. Save to outputs/reddit-optimized.md"
```

---

## Marketing Skills Best Practices

### 1. Reference Skills Explicitly in Commands
**Good:**
```bash
"Researcher: Use competitor-alternatives skill to analyze 7 competitors"
```

**Better:**
```bash
"Researcher: Use competitor-alternatives skill to create a positioning matrix for Commervia vs 7 competitors (Alibaba, IndiaMART, EC21, TradeKey, Global Sources, Made-in-China, ThomasNet). Focus on: commission model, verification process, target market, social media strategy."
```

### 2. Combine Multiple Skills
```bash
"Content Writer: Use copywriting for hook creation AND marketing-psychology for understanding buyer loss aversion. Create content that addresses fear of unreliable suppliers (psychology) with trust-building verification narrative (copywriting)."
```

### 3. Skills for Quality Control
```bash
"Devil's Advocate: Use copy-editing to check brand voice AND social-content to verify LinkedIn version follows B2B best practices (professional tone, 3-5 hashtags, data-driven). Flag any violations."
```

---

## Skill → Agent Matrix

| Skill | Researcher | Strategist | Writer | Optimizer | Devil's Advocate |
|-------|-----------|-----------|--------|-----------|-----------------|
| content-strategy | ✅ | ✅✅✅ | - | - | - |
| social-content | ✅ | ✅ | ✅ | ✅✅✅ | ✅ |
| competitor-alternatives | ✅✅✅ | - | - | - | - |
| copywriting | - | - | ✅✅✅ | ✅ | - |
| copy-editing | - | - | ✅ | - | ✅✅✅ |
| marketing-psychology | ✅ | ✅✅ | ✅✅ | ✅ | ✅ |
| marketing-ideas | - | ✅✅ | - | - | - |

**Legend:**
- ✅ = Uses skill
- ✅✅ = Primary skill for this agent
- ✅✅✅ = Critical skill for this agent

---

## Testing Marketing Skills Integration

### Quick Test
```bash
# Test if skills are accessible
"Researcher: List what marketing skills you have access to and briefly describe each."
```

### Skill-Specific Test
```bash
# Test competitor-alternatives skill
"Researcher: Use competitor-alternatives skill to compare Commervia's zero-commission model vs Alibaba's 15-20% commission. Create a buyer-benefit focused comparison. Save to outputs/commission-comparison.md"
```

### Multi-Agent Skill Flow
```bash
# Full workflow using skills
"Create content using full team:
1. Researcher: Use competitor-alternatives to find Alibaba's LinkedIn content gaps
2. Strategist: Use content-strategy to create theme addressing that gap
3. Content Writer: Use copywriting to write compelling base content
4. Platform Optimizer: Use social-content for all 5 platforms
5. Devil's Advocate: Use copy-editing to verify quality

Save to outputs/full-workflow-test.md"
```

---

## Summary

✅ **Marketing-skills plugin is enabled** (`.claude/settings.local.json`)
✅ **All agents have access** to 7 marketing skills
✅ **SKILL.md files updated** to reference relevant skills per agent
✅ **Agents use skills automatically** when invoked
✅ **You can explicitly reference skills** in commands for better results

**Key Principle:** Marketing skills provide professional marketing knowledge that agents can tap into, making content more strategic, persuasive, and platform-appropriate.
