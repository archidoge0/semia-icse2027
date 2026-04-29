---
name: brand-analyzer
description: This skill should be used when the user requests brand analysis, brand guidelines creation, brand audits, or establishing brand identity and consistency standards. It provides comprehensive frameworks for analyzing brand elements and creating actionable brand guidelines based on requirements.
---

# Brand Analyzer

## Overview

This skill enables comprehensive brand analysis and guidelines creation. It analyzes brand requirements, identifies brand personality and positioning, and generates professional brand guidelines documents. The skill uses established brand frameworks including Jung's 12 archetypes and industry-standard brand identity principles.

## When to Use This Skill

Use this skill when the user requests:
- Brand analysis or brand audit
- Creation of brand guidelines or brand standards
- Brand identity development or refinement
- Brand consistency evaluation
- Brand positioning and differentiation analysis
- Brand archetype identification
- Recommendations for brand improvements
- Documentation of existing brand elements

## Core Workflow

### Step 1: Determine Analysis Type

Identify what type of brand work is needed:

**A. New Brand Development**
- Starting from scratch or rebranding
- Requires comprehensive brand identity creation
- Output: Complete brand guidelines document

**B. Existing Brand Analysis**
- Analyzing current brand state
- Identifying inconsistencies and gaps
- Output: Brand analysis report with recommendations

**C. Quick Brand Audit**
- Fast assessment of brand health
- Checking for consistency issues
- Output: Quick audit checklist with scores

**D. Brand Guidelines Creation**
- Documenting existing brand elements
- Formalizing standards and rules
- Output: Professional brand guidelines

### Step 2: Gather Brand Information

Collect relevant information based on analysis type. Use the questions from `references/brand_analysis_framework.md` as a guide.

**Essential Information**:
- Brand name and tagline
- Mission and vision statements
- Core values
- Target audience details
- Industry and competitive context
- Existing brand materials (if any)

**Visual Identity Information**:
- Logo and variations
- Color palette (with codes)
- Typography (font families)
- Imagery style preferences
- Design elements

**Voice and Messaging**:
- Brand personality traits
- Tone of voice
- Key messages
- Value proposition
- Language preferences

**Additional Context**:
- Brand history and evolution
- Customer perception
- Competitive positioning
- Business goals
- Brand touchpoints

### Step 3: Analyze Brand Archetype

Identify the brand's personality using the 12 archetypes framework from `references/brand_archetypes.md`.

**Analysis Process**:
1. Review brand's core desire and goals
2. Assess personality traits and values
3. Consider target audience aspirations
4. Evaluate competitive positioning
5. Identify primary archetype (60-70% influence)
6. Identify secondary archetype (30-40% influence)

**Archetypes Quick Reference**:
- **Innocent**: Happiness, optimism, simplicity
- **Sage**: Knowledge, wisdom, expertise
- **Explorer**: Freedom, adventure, discovery
- **Outlaw**: Rebellion, disruption, change
- **Magician**: Transformation, vision, innovation
- **Hero**: Courage, achievement, mastery
- **Lover**: Passion, intimacy, beauty
- **Jester**: Fun, humor, enjoyment
- **Everyman**: Belonging, authenticity, relatability
- **Caregiver**: Nurturing, protection, support
- **Ruler**: Control, leadership, success
- **Creator**: Innovation, imagination, artistic expression

Load `references/brand_archetypes.md` for detailed characteristics, visual directions, and messaging patterns for each archetype.

### Step 4: Conduct Brand Analysis

Perform comprehensive analysis using the framework from `references/brand_analysis_framework.md`.

**Key Analysis Areas**:

**1. Brand Identity**
- Mission/vision clarity and alignment
- Values authenticity and consistency
- Personality definition and expression
- Archetype fit and application

**2. Visual Identity**
- Logo effectiveness and variations
- Color palette appropriateness and accessibility
- Typography hierarchy and readability
- Imagery style consistency
- Overall visual coherence

**3. Voice and Messaging**
- Voice consistency across channels
- Tone adaptation for contexts
- Message clarity and relevance
- Language effectiveness
- Value proposition strength

**4. Target Audience Alignment**
- Audience definition completeness
- Brand-audience fit
- Messaging resonance
- Visual appeal to audience
- Problem-solution alignment

**5. Market Position**
- Competitive differentiation
- Unique value proposition
- Market positioning clarity
- Brand promise delivery

**6. Brand Consistency**
- Cross-channel consistency
- Touchpoint alignment
- Quality standards maintenance
- Experience coherence

### Step 5: Generate Output Document

Create the appropriate deliverable based on analysis type using templates from `assets/`.

**Output Options**:

**A. Brand Guidelines Document** (`assets/brand_guidelines_template.md`)
- Complete, professional brand guidelines
- Includes all identity elements
- Usage rules and examples
- Application across channels
- Resource section

**B. Brand Analysis Report** (`assets/brand_analysis_report_template.md`)
- Comprehensive analysis findings
- Strengths and opportunities
- Competitive positioning
- Recommendations and roadmap
- Success metrics

**C. Quick Brand Audit** (`assets/quick_brand_audit_template.md`)
- Rapid assessment checklist
- Health scores by category
- Priority action items
- Consistency check across channels

**File Naming Convention**:
- Guidelines: `brand-guidelines-BRANDNAME-YYYY-MM-DD.md`
- Analysis: `brand-analysis-BRANDNAME-YYYY-MM-DD.md`
- Audit: `brand-audit-BRANDNAME-YYYY-MM-DD.md`

**Storage Location**:
Create in project root or in `brand-documents/` directory if multiple documents.

### Step 6: Provide Recommendations

Based on analysis, provide actionable recommendations:

**Prioritization Framework**:
- **High Impact + Low Effort**: Quick wins - do immediately
- **High Impact + High Effort**: Strategic initiatives - plan carefully
- **Low Impact + Low Effort**: Nice-to-haves - do when possible
- **Low Impact + High Effort**: Avoid - not worth resources

**Recommendation Categories**:
1. **Visual Identity Improvements**: Logo refinements, color adjustments, typography updates
2. **Voice and Messaging**: Tone consistency, message clarification, language refinement
3. **Documentation**: Creating or updating guidelines, standards documentation
4. **Consistency**: Fixing inconsistencies across touchpoints
5. **Strategic**: Repositioning, rebranding, major initiatives

### Step 7: Create Implementation Roadmap

Provide phased approach for implementing recommendations:

**Phase 1: Immediate (0-30 days)**
- Critical fixes
- Quick wins
- Documentation updates
- High-priority inconsistencies

**Phase 2: Short-term (1-3 months)**
- Medium-priority improvements
- Guideline development
- Team training
- Channel optimization

**Phase 3: Long-term (3-6+ months)**
- Strategic initiatives
- Major redesigns
- Comprehensive rollouts
- Measurement and refinement

## Advanced Features

### Competitive Brand Analysis

When comparing to competitors:
1. Identify 3-5 key competitors
2. Analyze their positioning and differentiation
3. Map brand attributes on positioning matrix
4. Identify gaps and opportunities
5. Recommend differentiation strategy

### Brand Health Scoring

Provide quantitative assessments:
- **Visual Identity**: Logo, colors, typography coherence
- **Brand Foundation**: Mission, values, personality clarity
- **Voice & Messaging**: Consistency and effectiveness
- **Consistency**: Cross-channel alignment
- **Audience Alignment**: Target fit and appeal
- **Differentiation**: Competitive uniqueness
- **Documentation**: Guidelines completeness

Scale: 1-10 for each category, with overall average.

### Multi-Channel Audit

Assess brand consistency across touchpoints:
- Website
- Social media (platform-specific)
- Email communications
- Print materials
- Packaging
- Signage and environmental
- Customer service
- Product/service delivery

## Usage Examples

### Example 1: New Brand Guidelines

**User Request**: "Create comprehensive brand guidelines for our eco-friendly packaging startup called GreenWrap."

**Execution**:
1. Ask discovery questions about mission, values, target audience
2. Gather visual identity details (colors, fonts, logo variations)
3. Identify brand archetype (likely Explorer or Caregiver)
4. Reference `references/brand_analysis_framework.md` for structure
5. Use `assets/brand_guidelines_template.md` as base
6. Fill in all sections with specific details
7. Save as `brand-guidelines-greenwrap-2025-03-15.md`
8. Provide implementation recommendations

### Example 2: Brand Audit

**User Request**: "Audit our existing brand for consistency issues."

**Execution**:
1. Request access to brand materials across channels
2. Use `references/brand_analysis_framework.md` audit checklist
3. Assess each brand element category
4. Score consistency across touchpoints
5. Identify gaps and inconsistencies
6. Use `assets/quick_brand_audit_template.md`
7. Complete all checklist items with findings
8. Provide prioritized action items
9. Save as `brand-audit-[name]-[date].md`

### Example 3: Brand Analysis with Recommendations

**User Request**: "Analyze our tech startup brand and suggest improvements."

**Execution**:
1. Gather current brand information
2. Load `references/brand_archetypes.md` to identify archetype
3. Use `references/brand_analysis_framework.md` for analysis structure
4. Evaluate all brand elements (visual, voice, positioning)
5. Assess competitive differentiation
6. Identify strengths and opportunities
7. Use `assets/brand_analysis_report_template.md`
8. Complete comprehensive report with scores
9. Provide implementation roadmap
10. Save as `brand-analysis-[name]-[date].md`

## Reference Files

This skill includes detailed reference documentation:

### `references/brand_analysis_framework.md`
Comprehensive framework covering:
- Core brand elements (identity, visual, voice, audience, position)
- Discovery and analysis questions
- Brand consistency checkpoints
- Guideline categories and structure
- Audit checklists
- Output frameworks

**When to load**: For any brand analysis or guidelines creation to ensure comprehensive coverage.

### `references/brand_archetypes.md`
Complete guide to Jung's 12 brand archetypes:
- Detailed descriptions of each archetype
- Core desires, goals, and strategies
- Voice and visual characteristics
- Example brands for each type
- How to identify and apply archetypes
- Mixed archetype strategies

**When to load**: When identifying brand personality or determining visual/voice direction.

## Asset Templates

This skill includes three professional templates in `assets/`:

### `brand_guidelines_template.md`
Complete brand guidelines document template with sections for:
- Brand story and foundation
- Visual identity (logo, colors, typography, imagery)
- Voice and messaging
- Brand applications (digital, print, environmental)
- Usage examples and checklist

### `brand_analysis_report_template.md`
Comprehensive analysis report template covering:
- Executive summary and key findings
- Detailed analysis of all brand elements
- Competitive positioning
- Touchpoint audit
- Strengths and opportunities
- Implementation roadmap with phases
- Success metrics

### `quick_brand_audit_template.md`
Rapid assessment checklist including:
- Visual identity verification
- Brand foundation check
- Voice and messaging evaluation
- Consistency across channels
- Audience alignment assessment
- Competitive position review
- Health scores and priority actions

## Best Practices

### Discovery Phase
- Ask open-ended questions to understand brand deeply
- Review all existing materials before making recommendations
- Understand business goals and how brand supports them
- Consider customer perspective and perception

### Analysis Phase
- Use both references files for comprehensive framework
- Be objective in assessments - identify both strengths and gaps
- Provide specific examples when noting issues
- Consider industry context and competitive landscape

### Documentation Phase
- Use clear, actionable language
- Include specific measurements and standards
- Provide both good and bad examples
- Make guidelines accessible and easy to follow

### Recommendation Phase
- Prioritize based on impact and effort
- Provide rationale for each recommendation
- Include estimated timelines and resources
- Connect recommendations to business goals

### Follow-up
- Suggest regular brand audits (quarterly or bi-annually)
- Recommend brand guideline updates as brand evolves
- Provide guidance on implementing changes
- Offer to create supporting materials

## Common Scenarios

### Scenario 1: Inconsistent Brand
**Symptoms**: Different colors/fonts across channels, unclear messaging
**Approach**: Quick audit → Identify inconsistencies → Prioritize fixes → Create guidelines
**Output**: Quick audit + Brand guidelines document

### Scenario 2: Undefined Brand
**Symptoms**: No clear values, personality, or visual standards
**Approach**: Discovery → Define all elements → Document in guidelines
**Output**: Complete brand guidelines document

### Scenario 3: Rebranding
**Symptoms**: Old brand doesn't fit current direction
**Approach**: Full analysis → Competitive positioning → New identity development
**Output**: Brand analysis report + New brand guidelines

### Scenario 4: Brand Expansion
**Symptoms**: Entering new market or launching new product line
**Approach**: Review core brand → Adapt for new context → Extension guidelines
**Output**: Brand guidelines with extension sections

## Tips for Effective Brand Analysis

1. **Start with Why**: Understanding purpose drives better brand decisions
2. **Think Long-term**: Brand should be enduring, not trendy
3. **Stay Authentic**: Brand must reflect true organizational values
4. **Be Consistent**: Repetition builds recognition
5. **Consider Context**: Brand exists in competitive and cultural context
6. **Measure Impact**: Track brand health metrics over time
7. **Evolve Thoughtfully**: Brands should evolve, but deliberately
8. **Empower Team**: Guidelines should enable, not restrict creativity

## [Additional Markdown]

### assets/brand_analysis_report_template.md

# Brand Analysis Report: {{BRAND_NAME}}

**Analysis Date**: {{DATE}}
**Analyst**: Brand Analyzer Skill

---

## Executive Summary

{{EXECUTIVE_SUMMARY_PARAGRAPH}}

**Key Findings**:
- {{KEY_FINDING_1}}
- {{KEY_FINDING_2}}
- {{KEY_FINDING_3}}

---

## 1. Brand Overview

### Current Brand State
{{CURRENT_BRAND_DESCRIPTION}}

### Industry Context
**Industry**: {{INDUSTRY}}
**Market Segment**: {{MARKET_SEGMENT}}
**Competitive Landscape**: {{COMPETITIVE_LANDSCAPE_SUMMARY}}

---

## 2. Brand Identity Analysis

### Mission and Vision
**Mission**: {{MISSION_STATEMENT}}
**Vision**: {{VISION_STATEMENT}}

**Assessment**: {{MISSION_VISION_ASSESSMENT}}

### Core Values
{{CORE_VALUES_LIST_WITH_ANALYSIS}}

**Alignment Score**: {{VALUES_ALIGNMENT_SCORE}}/10
**Notes**: {{VALUES_NOTES}}

### Brand Personality
**Identified Traits**: {{PERSONALITY_TRAITS}}
**Archetype**: {{BRAND_ARCHETYPE}}

**Analysis**: {{PERSONALITY_ANALYSIS}}

---

## 3. Visual Identity Analysis

### Logo Assessment
{{LOGO_ANALYSIS}}

**Strengths**:
- {{LOGO_STRENGTH_1}}
- {{LOGO_STRENGTH_2}}

**Opportunities**:
- {{LOGO_OPPORTUNITY_1}}
- {{LOGO_OPPORTUNITY_2}}

### Color Palette
**Current Colors**: {{CURRENT_COLORS}}

**Analysis**: {{COLOR_ANALYSIS}}

**Recommendations**:
- {{COLOR_RECOMMENDATION_1}}
- {{COLOR_RECOMMENDATION_2}}

### Typography
**Current Fonts**: {{CURRENT_FONTS}}

**Analysis**: {{TYPOGRAPHY_ANALYSIS}}

**Recommendations**:
- {{TYPOGRAPHY_RECOMMENDATION_1}}
- {{TYPOGRAPHY_RECOMMENDATION_2}}

### Imagery Style
**Current Approach**: {{CURRENT_IMAGERY_STYLE}}

**Analysis**: {{IMAGERY_ANALYSIS}}

**Consistency Score**: {{IMAGERY_CONSISTENCY_SCORE}}/10

---

## 4. Voice and Messaging Analysis

### Current Voice Characteristics
{{VOICE_CHARACTERISTICS_LIST}}

**Consistency**: {{VOICE_CONSISTENCY_ASSESSMENT}}

### Messaging Assessment
**Value Proposition Clarity**: {{VP_CLARITY_SCORE}}/10
**Key Messages**: {{KEY_MESSAGES_ASSESSMENT}}

**Analysis**: {{MESSAGING_ANALYSIS}}

### Language Patterns
**Observed Patterns**: {{LANGUAGE_PATTERNS}}
**Effectiveness**: {{LANGUAGE_EFFECTIVENESS}}

---

## 5. Target Audience Analysis

### Primary Audience
**Demographics**: {{DEMOGRAPHICS}}
**Psychographics**: {{PSYCHOGRAPHICS}}
**Pain Points**: {{PAIN_POINTS}}

### Audience Alignment
**Brand-Audience Fit**: {{AUDIENCE_FIT_SCORE}}/10

**Analysis**: {{AUDIENCE_ALIGNMENT_ANALYSIS}}

---

## 6. Competitive Positioning

### Key Competitors
1. {{COMPETITOR_1}}: {{COMPETITOR_1_POSITIONING}}
2. {{COMPETITOR_2}}: {{COMPETITOR_2_POSITIONING}}
3. {{COMPETITOR_3}}: {{COMPETITOR_3_POSITIONING}}

### Differentiation Analysis
**Unique Strengths**: {{UNIQUE_STRENGTHS}}
**Positioning Gap**: {{POSITIONING_GAP}}

**Competitive Advantage**: {{COMPETITIVE_ADVANTAGE}}

---

## 7. Brand Touchpoint Audit

### Digital Presence
| Touchpoint | Consistency | Quality | Notes |
|------------|-------------|---------|-------|
| Website | {{WEBSITE_CONSISTENCY}} | {{WEBSITE_QUALITY}} | {{WEBSITE_NOTES}} |
| Social Media | {{SOCIAL_CONSISTENCY}} | {{SOCIAL_QUALITY}} | {{SOCIAL_NOTES}} |
| Email | {{EMAIL_CONSISTENCY}} | {{EMAIL_QUALITY}} | {{EMAIL_NOTES}} |

### Physical Presence
| Touchpoint | Consistency | Quality | Notes |
|------------|-------------|---------|-------|
| Packaging | {{PACKAGING_CONSISTENCY}} | {{PACKAGING_QUALITY}} | {{PACKAGING_NOTES}} |
| Collateral | {{COLLATERAL_CONSISTENCY}} | {{COLLATERAL_QUALITY}} | {{COLLATERAL_NOTES}} |
| Signage | {{SIGNAGE_CONSISTENCY}} | {{SIGNAGE_QUALITY}} | {{SIGNAGE_NOTES}} |

---

## 8. Strengths and Opportunities

### Strengths
1. **{{STRENGTH_1_TITLE}}**: {{STRENGTH_1_DESCRIPTION}}
2. **{{STRENGTH_2_TITLE}}**: {{STRENGTH_2_DESCRIPTION}}
3. **{{STRENGTH_3_TITLE}}**: {{STRENGTH_3_DESCRIPTION}}

### Opportunities for Improvement
1. **{{OPPORTUNITY_1_TITLE}}**: {{OPPORTUNITY_1_DESCRIPTION}}
   - **Impact**: {{OPPORTUNITY_1_IMPACT}}
   - **Effort**: {{OPPORTUNITY_1_EFFORT}}
   - **Priority**: {{OPPORTUNITY_1_PRIORITY}}

2. **{{OPPORTUNITY_2_TITLE}}**: {{OPPORTUNITY_2_DESCRIPTION}}
   - **Impact**: {{OPPORTUNITY_2_IMPACT}}
   - **Effort**: {{OPPORTUNITY_2_EFFORT}}
   - **Priority**: {{OPPORTUNITY_2_PRIORITY}}

3. **{{OPPORTUNITY_3_TITLE}}**: {{OPPORTUNITY_3_DESCRIPTION}}
   - **Impact**: {{OPPORTUNITY_3_IMPACT}}
   - **Effort**: {{OPPORTUNITY_3_EFFORT}}
   - **Priority**: {{OPPORTUNITY_3_PRIORITY}}

---

## 9. Recommended Guidelines

Based on this analysis, the following brand guidelines are recommended:

### Visual Identity Guidelines
{{VISUAL_GUIDELINES_SUMMARY}}

### Voice and Messaging Guidelines
{{VOICE_GUIDELINES_SUMMARY}}

### Application Guidelines
{{APPLICATION_GUIDELINES_SUMMARY}}

---

## 10. Implementation Roadmap

### Phase 1: Immediate Actions (0-30 days)
- {{IMMEDIATE_ACTION_1}}
- {{IMMEDIATE_ACTION_2}}
- {{IMMEDIATE_ACTION_3}}

### Phase 2: Short-term Initiatives (1-3 months)
- {{SHORT_TERM_1}}
- {{SHORT_TERM_2}}
- {{SHORT_TERM_3}}

### Phase 3: Long-term Strategy (3-6 months)
- {{LONG_TERM_1}}
- {{LONG_TERM_2}}
- {{LONG_TERM_3}}

---

## 11. Success Metrics

### Brand Consistency Metrics
- **Visual Consistency**: Target {{VISUAL_CONSISTENCY_TARGET}}%
- **Voice Consistency**: Target {{VOICE_CONSISTENCY_TARGET}}%
- **Touchpoint Alignment**: Target {{TOUCHPOINT_ALIGNMENT_TARGET}}%

### Brand Perception Metrics
- **Brand Recognition**: {{RECOGNITION_METRIC}}
- **Brand Recall**: {{RECALL_METRIC}}
- **Brand Preference**: {{PREFERENCE_METRIC}}

### Tracking Methods
{{TRACKING_METHODS_DESCRIPTION}}

---

## 12. Conclusion

{{CONCLUSION_PARAGRAPH}}

### Next Steps
1. {{NEXT_STEP_1}}
2. {{NEXT_STEP_2}}
3. {{NEXT_STEP_3}}

---

## Appendices

### Appendix A: Research Methodology
{{METHODOLOGY_DESCRIPTION}}

### Appendix B: Source Materials
{{SOURCE_MATERIALS_LIST}}

### Appendix C: Additional Resources
{{ADDITIONAL_RESOURCES}}

---

**Report prepared by**: Brand Analyzer
**For questions or clarifications**: {{CONTACT_INFO}}

### assets/brand_guidelines_template.md

# {{BRAND_NAME}} Brand Guidelines

**Version**: {{VERSION}}
**Last Updated**: {{DATE}}
**Created by**: Brand Analysis

---

## Table of Contents
1. [Brand Story](#brand-story)
2. [Visual Identity](#visual-identity)
3. [Voice and Messaging](#voice-and-messaging)
4. [Brand Applications](#brand-applications)
5. [Usage Examples](#usage-examples)

---

## Brand Story

### Mission Statement
{{MISSION_STATEMENT}}

### Vision Statement
{{VISION_STATEMENT}}

### Core Values
{{CORE_VALUES_LIST}}

### Brand Personality
{{BRAND_PERSONALITY_DESCRIPTION}}

### Brand Archetype
**Primary**: {{PRIMARY_ARCHETYPE}}
**Secondary**: {{SECONDARY_ARCHETYPE}}

{{ARCHETYPE_DESCRIPTION}}

---

## Visual Identity

### Logo

#### Primary Logo
{{LOGO_DESCRIPTION}}

**Usage Guidelines**:
- Clear space: {{CLEAR_SPACE_RULE}}
- Minimum size: {{MINIMUM_SIZE}}
- File formats: SVG (preferred), PNG, EPS

#### Logo Variations
- **Full Color**: For standard use on light backgrounds
- **Monochrome**: For single-color applications
- **Reversed**: For use on dark backgrounds
- **Icon**: For small-space applications

**Do's**:
- ✓ Maintain proper clear space
- ✓ Use approved color versions
- ✓ Maintain aspect ratio

**Don'ts**:
- ✗ Distort or stretch the logo
- ✗ Change logo colors
- ✗ Add effects or shadows
- ✗ Rotate the logo

### Color Palette

#### Primary Colors
{{PRIMARY_COLORS_WITH_CODES}}

**Usage**: Primary colors should dominate brand materials, representing approximately 60-70% of color usage.

#### Secondary Colors
{{SECONDARY_COLORS_WITH_CODES}}

**Usage**: Secondary colors support and complement primary colors, used for accents and highlights (20-30% of usage).

#### Neutral Colors
{{NEUTRAL_COLORS_WITH_CODES}}

**Usage**: For backgrounds, text, and supporting elements (10-20% of usage).

#### Accessibility
All color combinations meet WCAG 2.1 AA standards for contrast:
{{ACCESSIBILITY_NOTES}}

### Typography

#### Primary Typeface
**Font Family**: {{PRIMARY_FONT}}
**Weights**: {{AVAILABLE_WEIGHTS}}
**Usage**: Headers, titles, key messaging

**Hierarchy**:
- H1: {{H1_SPECS}}
- H2: {{H2_SPECS}}
- H3: {{H3_SPECS}}

#### Secondary Typeface
**Font Family**: {{SECONDARY_FONT}}
**Weights**: {{AVAILABLE_WEIGHTS}}
**Usage**: Body text, descriptions, supporting content

**Specifications**:
- Body: {{BODY_SPECS}}
- Caption: {{CAPTION_SPECS}}

#### Font Pairing Rules
{{FONT_PAIRING_GUIDELINES}}

### Imagery Style

#### Photography
{{PHOTOGRAPHY_GUIDELINES}}

**Characteristics**:
- {{PHOTO_CHARACTERISTIC_1}}
- {{PHOTO_CHARACTERISTIC_2}}
- {{PHOTO_CHARACTERISTIC_3}}

#### Illustration
{{ILLUSTRATION_GUIDELINES}}

**Style Notes**:
- {{ILLUSTRATION_NOTE_1}}
- {{ILLUSTRATION_NOTE_2}}

#### Iconography
{{ICON_STYLE_DESCRIPTION}}

**Icon Guidelines**:
- Style: {{ICON_STYLE}}
- Weight: {{ICON_WEIGHT}}
- Corner radius: {{ICON_RADIUS}}
- Grid: {{ICON_GRID}}

---

## Voice and Messaging

### Brand Voice
{{BRAND_VOICE_DESCRIPTION}}

**Key Characteristics**:
1. {{VOICE_TRAIT_1}}: {{TRAIT_1_DESCRIPTION}}
2. {{VOICE_TRAIT_2}}: {{TRAIT_2_DESCRIPTION}}
3. {{VOICE_TRAIT_3}}: {{TRAIT_3_DESCRIPTION}}

### Tone Variations

The brand voice remains consistent, but tone adapts to context:

| Context | Tone | Example |
|---------|------|---------|
| {{CONTEXT_1}} | {{TONE_1}} | {{EXAMPLE_1}} |
| {{CONTEXT_2}} | {{TONE_2}} | {{EXAMPLE_2}} |
| {{CONTEXT_3}} | {{TONE_3}} | {{EXAMPLE_3}} |

### Language Guidelines

**Do Use**:
- {{LANGUAGE_DO_1}}
- {{LANGUAGE_DO_2}}
- {{LANGUAGE_DO_3}}

**Avoid**:
- {{LANGUAGE_DONT_1}}
- {{LANGUAGE_DONT_2}}
- {{LANGUAGE_DONT_3}}

### Key Messages

#### Value Proposition
{{VALUE_PROPOSITION}}

#### Messaging Pillars
1. **{{PILLAR_1_NAME}}**: {{PILLAR_1_DESCRIPTION}}
2. **{{PILLAR_2_NAME}}**: {{PILLAR_2_DESCRIPTION}}
3. **{{PILLAR_3_NAME}}**: {{PILLAR_3_DESCRIPTION}}

### Taglines
- Primary: {{PRIMARY_TAGLINE}}
- Secondary: {{SECONDARY_TAGLINE}}

---

## Brand Applications

### Digital

#### Website
{{WEBSITE_GUIDELINES}}

#### Social Media
{{SOCIAL_MEDIA_GUIDELINES}}

**Platform-Specific Notes**:
- **Instagram**: {{INSTAGRAM_NOTES}}
- **LinkedIn**: {{LINKEDIN_NOTES}}
- **Twitter**: {{TWITTER_NOTES}}
- **Facebook**: {{FACEBOOK_NOTES}}

#### Email
{{EMAIL_GUIDELINES}}

### Print

#### Business Collateral
{{PRINT_GUIDELINES}}

#### Packaging
{{PACKAGING_GUIDELINES}}

### Environmental

#### Signage
{{SIGNAGE_GUIDELINES}}

#### Office Space
{{OFFICE_SPACE_GUIDELINES}}

---

## Usage Examples

### Good Examples
{{GOOD_EXAMPLES_DESCRIPTION}}

### Bad Examples
{{BAD_EXAMPLES_DESCRIPTION}}

---

## Brand Consistency Checklist

Before releasing any brand material, verify:

**Visual Elements**:
- [ ] Logo usage follows guidelines
- [ ] Colors match approved palette
- [ ] Typography follows hierarchy
- [ ] Imagery style is consistent
- [ ] Layout maintains brand principles

**Voice and Messaging**:
- [ ] Tone matches brand personality
- [ ] Language aligns with guidelines
- [ ] Key messages are reinforced
- [ ] Content serves brand goals

**Quality Standards**:
- [ ] All materials are high-quality
- [ ] Brand promise is communicated
- [ ] Target audience is considered
- [ ] Brand experience is cohesive

---

## Resources and Contacts

### Asset Downloads
{{ASSET_DOWNLOAD_LOCATIONS}}

### Brand Team Contacts
{{BRAND_TEAM_CONTACTS}}

### Approval Process
{{APPROVAL_PROCESS}}

---

**Questions?** Contact {{BRAND_CONTACT_EMAIL}}

### assets/quick_brand_audit_template.md

# Quick Brand Audit: {{BRAND_NAME}}

**Date**: {{DATE}}
**Audited by**: Brand Analyzer

---

## 1. Visual Identity Check

### Logo
- [ ] Logo files are properly organized
- [ ] Clear space rules are defined
- [ ] Minimum size specifications exist
- [ ] Color variations available (full, mono, reversed)
- [ ] File formats complete (SVG, PNG, EPS)

**Status**: {{LOGO_STATUS}}
**Notes**: {{LOGO_NOTES}}

### Color Palette
- [ ] Primary colors defined with hex/RGB/CMYK codes
- [ ] Secondary colors documented
- [ ] Neutral colors specified
- [ ] Color accessibility verified (WCAG standards)
- [ ] Usage guidelines provided

**Status**: {{COLOR_STATUS}}
**Notes**: {{COLOR_NOTES}}

### Typography
- [ ] Primary typeface identified
- [ ] Secondary typeface specified
- [ ] Font weights documented
- [ ] Type hierarchy established
- [ ] Web/print alternatives noted

**Status**: {{TYPOGRAPHY_STATUS}}
**Notes**: {{TYPOGRAPHY_NOTES}}

---

## 2. Brand Foundation Check

### Mission & Vision
- [ ] Mission statement exists and is clear
- [ ] Vision statement is defined
- [ ] Both are actively communicated
- [ ] Team members can articulate them
- [ ] Aligned with business goals

**Status**: {{MISSION_VISION_STATUS}}
**Current Mission**: {{MISSION}}
**Current Vision**: {{VISION}}

### Core Values
- [ ] Values are documented
- [ ] Values are authentic and specific
- [ ] Values guide decision-making
- [ ] Values reflected in brand actions
- [ ] Team embodies the values

**Status**: {{VALUES_STATUS}}
**Current Values**: {{VALUES_LIST}}

### Brand Personality
- [ ] Personality traits defined
- [ ] Brand archetype identified
- [ ] Personality consistent across touchpoints
- [ ] Differentiates from competitors
- [ ] Resonates with target audience

**Status**: {{PERSONALITY_STATUS}}
**Traits**: {{PERSONALITY_TRAITS}}

---

## 3. Voice and Messaging Check

### Brand Voice
- [ ] Voice characteristics documented
- [ ] Voice is distinctive and recognizable
- [ ] Tone variations for contexts defined
- [ ] Voice guidelines are accessible
- [ ] Consistency across channels

**Status**: {{VOICE_STATUS}}
**Characteristics**: {{VOICE_CHARACTERISTICS}}

### Key Messages
- [ ] Value proposition is clear
- [ ] Key messages documented
- [ ] Messages are consistent
- [ ] Messaging prioritized
- [ ] Messages tailored to audiences

**Status**: {{MESSAGING_STATUS}}
**Value Prop**: {{VALUE_PROPOSITION}}

---

## 4. Brand Consistency Check

### Across Channels
| Channel | Consistent | Notes |
|---------|------------|-------|
| Website | {{WEBSITE_CONSISTENCY}} | {{WEBSITE_NOTES}} |
| Social Media | {{SOCIAL_CONSISTENCY}} | {{SOCIAL_NOTES}} |
| Email | {{EMAIL_CONSISTENCY}} | {{EMAIL_NOTES}} |
| Print Materials | {{PRINT_CONSISTENCY}} | {{PRINT_NOTES}} |
| Packaging | {{PACKAGING_CONSISTENCY}} | {{PACKAGING_NOTES}} |

### Inconsistencies Found
{{INCONSISTENCIES_LIST}}

---

## 5. Target Audience Alignment

### Audience Definition
- [ ] Target audience clearly defined
- [ ] Demographics documented
- [ ] Psychographics understood
- [ ] Pain points identified
- [ ] Customer journey mapped

**Status**: {{AUDIENCE_STATUS}}
**Primary Audience**: {{PRIMARY_AUDIENCE}}

### Brand-Audience Fit
- [ ] Brand appeals to target audience
- [ ] Messaging resonates
- [ ] Visual style attracts audience
- [ ] Brand solves audience problems
- [ ] Emotional connection established

**Fit Score**: {{FIT_SCORE}}/10
**Notes**: {{FIT_NOTES}}

---

## 6. Competitive Position

### Differentiation
- [ ] Unique value proposition clear
- [ ] Competitive advantages identified
- [ ] Positioning distinct from competitors
- [ ] Brand personality differentiated
- [ ] Visual identity stands out

**Status**: {{DIFFERENTIATION_STATUS}}
**Key Differentiators**: {{DIFFERENTIATORS}}

### Competitive Analysis
**Main Competitors**: {{COMPETITORS_LIST}}
**Positioning vs. Competitors**: {{COMPETITIVE_POSITION}}

---

## 7. Brand Guidelines

### Documentation
- [ ] Brand guidelines document exists
- [ ] Guidelines are comprehensive
- [ ] Easy to access and use
- [ ] Regularly updated
- [ ] Includes examples (good/bad)

**Status**: {{GUIDELINES_STATUS}}
**Last Updated**: {{GUIDELINES_DATE}}

### Coverage
- [ ] Logo usage covered
- [ ] Color usage explained
- [ ] Typography guidelines included
- [ ] Voice and tone documented
- [ ] Application examples provided

**Completeness**: {{COMPLETENESS_SCORE}}/10

---

## 8. Overall Brand Health Score

| Category | Score | Status |
|----------|-------|--------|
| Visual Identity | {{VISUAL_SCORE}}/10 | {{VISUAL_STATUS}} |
| Brand Foundation | {{FOUNDATION_SCORE}}/10 | {{FOUNDATION_STATUS}} |
| Voice & Messaging | {{VOICE_SCORE}}/10 | {{VOICE_STATUS}} |
| Consistency | {{CONSISTENCY_SCORE}}/10 | {{CONSISTENCY_STATUS}} |
| Audience Alignment | {{AUDIENCE_SCORE}}/10 | {{AUDIENCE_STATUS}} |
| Differentiation | {{DIFF_SCORE}}/10 | {{DIFF_STATUS}} |
| Documentation | {{DOC_SCORE}}/10 | {{DOC_STATUS}} |

**Overall Brand Health**: {{OVERALL_SCORE}}/10

---

## 9. Priority Actions

### High Priority (Fix Immediately)
1. {{HIGH_PRIORITY_1}}
2. {{HIGH_PRIORITY_2}}
3. {{HIGH_PRIORITY_3}}

### Medium Priority (Address Soon)
1. {{MEDIUM_PRIORITY_1}}
2. {{MEDIUM_PRIORITY_2}}
3. {{MEDIUM_PRIORITY_3}}

### Low Priority (Future Enhancement)
1. {{LOW_PRIORITY_1}}
2. {{LOW_PRIORITY_2}}
3. {{LOW_PRIORITY_3}}

---

## 10. Summary and Recommendations

### Strengths
{{STRENGTHS_SUMMARY}}

### Weaknesses
{{WEAKNESSES_SUMMARY}}

### Immediate Recommendations
{{IMMEDIATE_RECOMMENDATIONS}}

### Long-term Recommendations
{{LONGTERM_RECOMMENDATIONS}}

---

**Next Audit Date**: {{NEXT_AUDIT_DATE}}
**Auditor Notes**: {{AUDITOR_NOTES}}

### references/brand_analysis_framework.md

# Brand Analysis Framework

This document provides a comprehensive framework for analyzing brand requirements and creating actionable guidelines.

## Core Brand Elements to Analyze

### 1. Brand Identity
- **Brand Name**: Official name and any variations
- **Tagline/Slogan**: Core messaging statements
- **Mission Statement**: Why the brand exists
- **Vision Statement**: Where the brand is headed
- **Core Values**: Fundamental beliefs and principles
- **Brand Personality**: Human characteristics (e.g., innovative, trustworthy, bold)
- **Brand Archetype**: Jung's 12 archetypes (Hero, Sage, Explorer, etc.)

### 2. Visual Identity
- **Logo**: Primary, secondary, and icon variations
- **Color Palette**: Primary, secondary, and accent colors (with hex codes)
- **Typography**: Font families for headers, body text, and special uses
- **Imagery Style**: Photography, illustration, iconography preferences
- **Layout Principles**: Grid systems, spacing, composition rules
- **Design Elements**: Patterns, textures, shapes, icons

### 3. Voice and Tone
- **Brand Voice**: Consistent personality across all communications
- **Tone Variations**: How voice adapts to different contexts
- **Language Guidelines**: Word choices, phrases to use/avoid
- **Writing Style**: Formal vs. casual, technical vs. accessible
- **Messaging Pillars**: Key themes to emphasize

### 4. Target Audience
- **Demographics**: Age, location, income, education, occupation
- **Psychographics**: Values, interests, lifestyle, attitudes
- **Pain Points**: Problems the brand solves
- **Motivations**: What drives purchase decisions
- **Customer Journey**: Touchpoints and experiences

### 5. Market Position
- **Industry**: Sector and category
- **Competitors**: Direct and indirect competition
- **Unique Value Proposition**: What sets the brand apart
- **Market Segment**: Niche or positioning
- **Brand Promise**: What customers can expect

## Analysis Questions

### Discovery Questions
1. What problem does this brand solve?
2. Who is the ideal customer?
3. What emotions should the brand evoke?
4. What are the brand's non-negotiables?
5. How should people feel after interacting with the brand?
6. What makes this brand different from competitors?
7. What are the brand's long-term goals?
8. What are the key brand touchpoints?

### Visual Identity Questions
1. What colors represent the brand best? Why?
2. What visual style matches the brand personality?
3. What imagery resonates with the target audience?
4. How should the logo be used across different contexts?
5. What design elements create brand recognition?

### Voice and Messaging Questions
1. If the brand were a person, how would they speak?
2. What topics should the brand discuss?
3. What language does the target audience use?
4. How formal or casual should communications be?
5. What stories does the brand tell?

## Brand Consistency Checkpoints

### Visual Consistency
- Logo usage is correct across all materials
- Color palette is applied consistently
- Typography follows established hierarchy
- Imagery style is cohesive
- Layout principles are maintained

### Voice Consistency
- Tone matches brand personality
- Messaging aligns with brand values
- Language is appropriate for audience
- Key messages are reinforced
- Brand story is consistent

### Experience Consistency
- Customer touchpoints reflect brand values
- Quality standards are maintained
- Brand promise is delivered
- Interactions reinforce brand personality

## Brand Guideline Categories

### Essential Guidelines
1. **Logo Guidelines**: Usage rules, clear space, minimum sizes, color variations, prohibited uses
2. **Color System**: Primary/secondary palettes, color codes, usage rules, accessibility
3. **Typography**: Font families, weights, sizes, hierarchy, pairings
4. **Voice and Tone**: Personality traits, writing style, do's and don'ts
5. **Core Messaging**: Value proposition, key messages, taglines

### Extended Guidelines
6. **Photography Style**: Subject matter, composition, lighting, editing
7. **Illustration Style**: Technique, color usage, subject matter
8. **Iconography**: Style, size, usage rules
9. **Motion and Animation**: Timing, easing, style
10. **Digital Guidelines**: Website, social media, email
11. **Print Guidelines**: Business cards, letterhead, packaging
12. **Environmental Guidelines**: Signage, office spaces, retail

## Brand Audit Checklist

### Current State Assessment
- [ ] Review all existing brand materials
- [ ] Catalog visual assets (logos, colors, fonts)
- [ ] Analyze current messaging and voice
- [ ] Identify inconsistencies
- [ ] Document current audience perception
- [ ] Review competitor positioning
- [ ] Assess brand touchpoints

### Gap Analysis
- [ ] Compare current state to desired state
- [ ] Identify missing brand elements
- [ ] Note areas of confusion or inconsistency
- [ ] Highlight opportunities for improvement
- [ ] Prioritize updates needed

## Output Framework

### Brand Guidelines Document Structure
1. **Introduction**: Brand story, mission, vision, values
2. **Visual Identity**: Logo, colors, typography, imagery
3. **Voice and Messaging**: Personality, tone, key messages
4. **Applications**: How to apply brand across channels
5. **Examples**: Good and bad usage examples
6. **Resources**: Asset downloads, contacts, approval process

### references/brand_archetypes.md

# Brand Archetypes Reference

Based on Carl Jung's 12 archetypes, brands can embody specific personality types that resonate with target audiences.

## The 12 Brand Archetypes

### 1. The Innocent
**Core Desire**: To experience paradise and happiness
**Goal**: To be happy
**Strategy**: Do things right
**Voice**: Optimistic, honest, pure, simple
**Example Brands**: Dove, Coca-Cola, Nintendo
**Best For**: Brands associated with goodness, morality, simplicity, nostalgia, or childhood

### 2. The Sage
**Core Desire**: To find truth and understanding
**Goal**: To use intelligence and analysis to understand the world
**Strategy**: Seek out information and knowledge
**Voice**: Knowledgeable, thoughtful, analytical, wise
**Example Brands**: Google, BBC, TED, Harvard
**Best For**: Educational brands, thought leaders, research organizations

### 3. The Explorer
**Core Desire**: Freedom to discover and experience new things
**Goal**: To experience a better, more authentic life
**Strategy**: Journey, seek out new experiences, escape boredom
**Voice**: Adventurous, independent, ambitious, individualistic
**Example Brands**: Patagonia, Jeep, The North Face, REI
**Best For**: Outdoor brands, adventure travel, innovative products

### 4. The Outlaw
**Core Desire**: Revolution and change
**Goal**: To overturn what isn't working
**Strategy**: Disrupt, destroy, shock
**Voice**: Rebellious, disruptive, bold, provocative
**Example Brands**: Harley-Davidson, Virgin, Diesel
**Best For**: Disruptive brands, unconventional products, countercultural movements

### 5. The Magician
**Core Desire**: Understanding fundamental laws of the universe
**Goal**: Make dreams come true
**Strategy**: Develop a vision and live by it
**Voice**: Visionary, charismatic, spiritual, transformative
**Example Brands**: Disney, Apple, Tesla
**Best For**: Transformative brands, technology, entertainment, aspirational products

### 6. The Hero
**Core Desire**: To prove worth through courageous acts
**Goal**: To exert mastery and improve the world
**Strategy**: Be as strong and competent as possible
**Voice**: Confident, courageous, inspiring, honest
**Example Brands**: Nike, FedEx, BMW, U.S. Army
**Best For**: Sports brands, performance products, challenges, achievement

### 7. The Lover
**Core Desire**: Intimacy and experience
**Goal**: To be in a relationship with people, work, and surroundings they love
**Strategy**: Become more attractive physically, emotionally, and in every way
**Voice**: Passionate, sensual, intimate, warm
**Example Brands**: Victoria's Secret, Chanel, Godiva, Häagen-Dazs
**Best For**: Beauty, fashion, luxury, indulgent products

### 8. The Jester
**Core Desire**: To live in the moment with full enjoyment
**Goal**: To have a great time and lighten up the world
**Strategy**: Play, make jokes, be funny
**Voice**: Playful, humorous, fun-loving, irreverent
**Example Brands**: Old Spice, M&M's, Ben & Jerry's, Dollar Shave Club
**Best For**: Fun products, entertainment, lighthearted brands

### 9. The Everyman
**Core Desire**: To belong and connect with others
**Goal**: To be accepted and fit in
**Strategy**: Develop ordinary solid virtues, be down to earth
**Voice**: Friendly, relatable, authentic, humble
**Example Brands**: IKEA, Target, Home Depot, Levi's
**Best For**: Everyday products, accessible brands, community-focused

### 10. The Caregiver
**Core Desire**: To protect and care for others
**Goal**: To help others
**Strategy**: Do things for others
**Voice**: Caring, nurturing, compassionate, generous
**Example Brands**: Johnson & Johnson, Campbell's, Volvo, UNICEF
**Best For**: Healthcare, nonprofit, family products, safety-focused

### 11. The Ruler
**Core Desire**: Control and order
**Goal**: To create prosperous, successful family or community
**Strategy**: Exercise power and leadership
**Voice**: Authoritative, confident, commanding, articulate
**Example Brands**: Mercedes-Benz, Rolex, Microsoft, American Express
**Best For**: Luxury brands, premium products, established leaders

### 12. The Creator
**Core Desire**: To create things of enduring value
**Goal**: To realize a vision
**Strategy**: Develop artistic control and skill
**Voice**: Creative, imaginative, innovative, artistic
**Example Brands**: Lego, Adobe, Crayola, Etsy
**Best For**: Creative tools, artistic products, innovation-focused brands

## How to Identify Brand Archetype

### Analysis Questions
1. What is the brand's primary motivation?
2. What emotional need does it fulfill for customers?
3. What personality traits best describe the brand?
4. How does the brand position itself against competitors?
5. What stories does the brand tell?
6. What customer aspirations does it address?

### Mixed Archetypes
Many brands embody a primary archetype with secondary influences:
- **Primary Archetype**: Dominant personality (60-70%)
- **Secondary Archetype**: Complementary traits (30-40%)

Example: Apple is primarily **Magician** (transformation, innovation) with **Creator** (artistic expression) influences.

## Archetype Application

### Visual Identity
Each archetype suggests specific visual directions:
- **Innocent**: Soft colors, rounded shapes, clean design
- **Sage**: Neutral tones, structured layouts, serif fonts
- **Explorer**: Earthy tones, rugged textures, bold typography
- **Outlaw**: Dark colors, edgy design, unconventional layouts
- **Magician**: Rich colors, mysterious imagery, elegant design
- **Hero**: Bold colors, strong typography, dynamic compositions
- **Lover**: Warm colors, flowing lines, elegant details
- **Jester**: Bright colors, playful elements, quirky design
- **Everyman**: Approachable colors, simple design, friendly fonts
- **Caregiver**: Soft colors, gentle curves, welcoming design
- **Ruler**: Rich colors, premium materials, classic design
- **Creator**: Vibrant colors, artistic elements, innovative layouts

### Voice and Messaging
Each archetype has characteristic communication patterns:
- **Innocent**: Simple, optimistic, honest language
- **Sage**: Informative, analytical, thoughtful content
- **Explorer**: Adventurous, independent, inspiring messaging
- **Outlaw**: Bold, provocative, challenging statements
- **Magician**: Visionary, transformative, aspirational language
- **Hero**: Confident, motivating, achievement-focused
- **Lover**: Sensual, intimate, emotional communication
- **Jester**: Humorous, playful, entertaining content
- **Everyman**: Friendly, relatable, down-to-earth language
- **Caregiver**: Compassionate, supportive, nurturing messaging
- **Ruler**: Authoritative, confident, commanding language
- **Creator**: Imaginative, innovative, artistic expression


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "veeramanikandanr48",
  "slug": "brand-analyzer",
  "displayName": "Brand Analyzer",
  "latest": {
    "version": "0.1.0",
    "publishedAt": 1769869738566,
    "commit": "https://github.com/clawdbot/skills/commit/1ec00a7add7740c6e05ecf6c6efa89144ff77e52"
  },
  "history": []
}
```

### index.js

```javascript
export default async function brand_analyzer(input) {
  console.log("🧠 Running skill: brand-analyzer");
  
  // TODO: implement actual logic for this skill
  return {
    message: "Skill 'brand-analyzer' executed successfully!",
    input
  };
}
```

### package.json

```json
{
  "name": "@ai-labs-claude-skills/brand-analyzer",
  "version": "1.0.0",
  "description": "Claude AI skill: brand-analyzer",
  "main": "index.js",
  "files": [
    "."
  ],
  "license": "MIT",
  "author": "AI Labs"
}
```

