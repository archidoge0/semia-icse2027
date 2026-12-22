# Employee Offboarding Manager

Generate complete offboarding checklists and transition plans when an employee leaves.

## Usage

Tell the agent who's leaving, their role, department, and last day. It produces:

1. **IT & Access Revocation Checklist** — accounts, devices, badges, VPN, cloud services
2. **Knowledge Transfer Plan** — critical docs, ongoing projects, key contacts, handover meetings
3. **HR & Compliance Checklist** — final paycheck, benefits termination, NDA reminders, exit interview
4. **Manager Transition Plan** — interim coverage, hiring timeline, team communication
5. **Timeline** — day-by-day schedule from notice to last day

## Example

```
Offboard: Sarah Chen, Senior Product Manager, Product team. Last day: March 15.
She owns the Q2 roadmap, runs weekly stakeholder syncs, and has admin access to Jira, Figma, and Amplitude.
```

The agent returns a full offboarding package with nothing missed.

## Why This Matters

Botched offboarding costs companies $50K+ per incident — lost knowledge, dangling access (security risk), compliance gaps, and team disruption. Most companies use a spreadsheet someone made in 2019.

## Works With

Any AI agent platform. No API keys needed — pure context skill.

---

Built by [AfrexAI](https://afrexai-cto.github.io/context-packs/) — AI context packs for business teams.

Get the full **Professional Services Context Pack** ($47) for HR, operations, and compliance automation: https://afrexai-cto.github.io/context-packs/

Calculate what bad processes cost your company: https://afrexai-cto.github.io/ai-revenue-calculator/

## [Additional Markdown]

### README.md

# Employee Offboarding Manager

Stop losing institutional knowledge and leaving security gaps when people leave.

This skill generates complete, role-specific offboarding packages: IT access revocation, knowledge transfer plans, HR compliance checklists, and manager transition timelines.

**No more "did anyone revoke their AWS access?" three months later.**

## What You Get

- IT & access revocation checklist (SaaS, cloud, physical)
- Knowledge transfer plan with handover schedule
- HR & compliance checklist (payroll, benefits, legal)
- Manager transition plan with interim coverage
- Day-by-day timeline from notice to departure

## Install

```bash
clawhub install afrexai-offboarding
```

## Part of the AfrexAI Context Pack Series

This is a free taste. The full [Professional Services Context Pack](https://afrexai-cto.github.io/context-packs/) ($47) includes 40+ business automation contexts for HR, finance, operations, and compliance.

**See what broken processes cost you →** [AI Revenue Calculator](https://afrexai-cto.github.io/ai-revenue-calculator/)

**Set up your AI agent in 5 minutes →** [Agent Setup Wizard](https://afrexai-cto.github.io/agent-setup/)


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "1kalin",
  "slug": "afrexai-offboarding",
  "displayName": "Employee Offboarding Manager",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1770983001289,
    "commit": "https://github.com/openclaw/skills/commit/0cedecb3c68111689a609b1a0524ccfb640c0ca0"
  },
  "history": []
}
```

