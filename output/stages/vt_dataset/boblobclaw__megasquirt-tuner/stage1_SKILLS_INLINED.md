---
name: megasquirt-tuner
description: Megasquirt ECU tuning and calibration using TunerStudio. Use when working with Megasquirt engine management systems for: (1) VE table tuning and fuel map optimization, (2) Ignition timing maps and spark advance, (3) Idle control and warmup enrichment, (4) AFR target tuning and closed-loop feedback, (5) Sensor calibration (TPS, MAP, CLT, IAT, O2), (6) Acceleration enrichment and deceleration fuel cut, (7) Boost control and launch control setup, (8) Datalog analysis and troubleshooting, (9) Base engine configuration and injector setup, (10) MSQ tune file analysis and safety review, (11) Any Megasquirt/TunerStudio ECU tuning tasks.
---

# Megasquirt ECU Tuning with TunerStudio

Guidance for tuning Megasquirt engine management systems using TunerStudio software.

## Core Concepts

### Required Fuel Equation
Megasquirt calculates fuel delivery using:
```
Pulse Width = Required Fuel × VE% × MAP × AFR Target Correction × Air Density × Warmup × Accel Enrichment × Other Corrections
```

**Required Fuel** is the base injector pulse width at 100% VE, 100kPa MAP, standard temperature.

### Key Tuning Tables

| Table | Purpose | Typical Resolution |
|-------|---------|-------------------|
| VE Table | Volumetric efficiency vs RPM/MAP | 16×16 or 12×12 |
| AFR Target | Desired air-fuel ratio vs RPM/MAP | 12×12 |
| Spark Advance | Ignition timing vs RPM/MAP | 12×12 or 16×16 |
| Warmup Enrichment | Fuel correction vs coolant temp | 10-20 points |
| TPS-based Accel | Accel enrichment vs TPSdot | 10-20 points |
| MAP-based Accel | Accel enrichment vs MAPdot | 10-20 points |

## Tuning Workflow

### 1. Base Configuration
Before tuning, verify:
- Engine displacement and cylinder count
- Injector flow rate (cc/min or lb/hr)
- Injector staging (simultaneous, alternating, sequential)
- Required Fuel calculation matches injector size
- Ignition input/output settings match hardware
- Trigger wheel and ignition mode configured

### 2. Sensor Calibration
Calibrate sensors before tuning:
- **CLT (Coolant Temp)**: Set resistance values at known temps
- **IAT (Intake Air Temp)**: Similar to CLT
- **TPS**: Set closed and WOT positions (0-100%)
- **MAP**: Verify atmospheric reading at key-on
- **O2 Sensor**: Calibrate wideband controller output range

### 3. VE Table Tuning (Speed Density)

**Method 1: Wideband O2 Feedback**
1. Enable EGO correction with moderate authority (±15-20%)
2. Set realistic AFR targets
3. Run engine at steady state (fixed RPM/load cell)
4. Allow EGO to correct, note correction percentage
5. Adjust VE by inverse of correction (if +10% correction, increase VE by 10%)
6. Save and move to next cell

**Method 2: Calculate from Measured AFR**
```
New VE = Current VE × (Measured AFR / Target AFR)
```

**Tuning Order:**
1. Start with idle region (600-1000 RPM, 30-50kPa)
2. Light cruise (1500-2500 RPM, 40-60kPa)
3. Part throttle acceleration
4. WOT high load
5. Transition regions

### 4. AFR Target Table

Set targets based on application:

| Condition | Target AFR | Lambda |
|-----------|-----------|--------|
| Idle | 13.5-14.5 | 0.92-0.99 |
| Light Cruise | 14.5-15.5 | 0.99-1.06 |
| Part Throttle | 13.5-14.5 | 0.92-0.99 |
| WOT Naturally Aspirated | 12.5-13.0 | 0.85-0.88 |
| WOT Turbo/Supercharged | 11.5-12.5 | 0.78-0.85 |

### 5. Ignition Timing

**Base Settings:**
- Set cranking advance (typically 10-20° BTDC)
- Set idle advance (typically 15-25° BTDC)
- Build spark table following engine-specific guidelines

**Typical Spark Advance Table (Naturally Aspirated):**
- Low RPM/High Load: 10-20°
- Low RPM/Low Load: 25-35°
- High RPM/High Load: 25-35°
- High RPM/Low Load: 35-45°

**Knock Considerations:**
- Reduce timing 1-2° at a time if knock detected
- Add more fuel in knock-prone areas
- Use knock sensor feedback if available

### 6. Idle Control

**Idle Valve PWM Settings:**
- Closed position: PWM at hot idle (typically 20-40%)
- Open position: PWM for cold start (typically 60-80%)
- Cranking position: PWM during start (typically 50-70%)

**Idle Target RPM Table:**
- Hot: 700-900 RPM
- Cold (0°C): 1200-1500 RPM
- Interpolate between

### 7. Warmup Enrichment

**Afterstart Enrichment:**
- Duration: 30-200 cycles (engine revolutions)
- Amount: 20-40% additional fuel
- Taper to zero over duration

**Warmup Enrichment Curve:**
- -40°C: 150-200%
- 0°C: 120-140%
- 70°C (operating): 100%

### 8. Acceleration Enrichment

**TPS-based (Alpha-N blending):**
- Threshold: 5-10%/sec TPSdot
- Enrichment: 10-30% added fuel
- Decay: 0.5-2 seconds

**MAP-based (for MAP-dot systems):**
- Threshold: 10-30 kPa/sec
- Enrichment scales with rate of change

**Cold Multiplier:**
- Increase accel enrichment when cold (1.5-3× at -20°C)

## Advanced Features

### Boost Control

**Open Loop:**
- Duty cycle table vs RPM/target boost

**Closed Loop (if supported):**
- PID parameters for wastegate control
- Target boost table vs RPM/gear

### Launch Control

- Set RPM limit (typically 4000-6000 RPM)
- Configure retard timing during launch (0-10° BTDC)
- Set fuel/ignition cut method

### Flat Shift

- Maintain throttle during shifts
- Brief fuel/ignition cut at shift point
- Retain boost between gears

## Datalog Analysis

### Key Parameters to Log

| Parameter | What to Watch |
|-----------|---------------|
| RPM | Stability, limiter hits |
| MAP | Response to throttle, leaks |
| AFR (wideband) | Deviation from target |
| EGO Correction | Should stay within ±10% |
| CLT | Reaches operating temp |
| IAT | Heat soak effects |
| Spark Advance | Matches table |
| Injector PW | Headroom, max duty cycle |
| TPS | Smooth operation, TPSdot |

### Common Issues

**Lean at Tip-In:**
- Increase TPS-based accel enrichment
- Check MAPdot sensitivity

**Rich at Decel:**
- Enable deceleration fuel cut (DFCO)
- Set appropriate TPS threshold (typically <10%)
- Set RPM threshold above idle

**Idle Hunting:**
- Check for vacuum leaks
- Adjust idle PID gains
- Verify TPS closed position
- Check ignition timing stability

**Knock at High Load:**
- Reduce spark advance in affected cells
- Enrich mixture (reduce target AFR)

## TunerStudio Specific

### Project Setup
1. Create new project → select firmware (MS1, MS2, MS3)
2. Load base tune (.msq file) or start from default
3. Connect to controller (serial, USB, or Bluetooth)
4. Sync with controller to load current settings

### Tuning Interface
- **Basic/Customize Tuning**: Navigate tables
- **Table**: View/edit individual tables
- **Runtime Data**: Real-time monitoring
- **Datalog**: Record and playback logs

### Auto-Tune
- Enable VEAL (VE Analyze Live) with wideband
- Set acceptable AFR range
- Drive through as many cells as possible
- Review and accept changes
- Disable when done

### Safety Limits

**Rev Limiter:**
- Soft limit: retard timing
- Hard limit: fuel/ignition cut
- Set 200-500 RPM above max desired

**Overboost Protection:**
- Fuel cut above target pressure
- Ignition cut option

**Lean Cut:**
- Disable injectors if AFR exceeds safe threshold
- Typically 15:1+ under load

## MSQ Tune File Analysis

The skill can analyze `.msq` tune files to identify safety issues, optimization opportunities, and configuration problems.

### Using the Analyzer

Run the analysis script on any MSQ file:

```bash
python3 scripts/analyze_msq.py your_tune.msq
```

Or provide the tune file content directly for analysis.

### How to Provide the MSQ File

**Option 1: Paste the file content** (Recommended)
- Open the `.msq` file in a text editor (it's plain text)
- Copy the entire content
- Paste it directly into the chat: "Analyze this MSQ file: [paste content]"

**Option 2: Upload the file**
- If your chat interface supports file attachments, attach the `.msq` file directly
- The skill will read and analyze it

**Option 3: Provide a file path** (if running locally)
```bash
python3 scripts/analyze_msq.py /path/to/your/tune.msq
```

**Security Restrictions for Script Usage:**
- Only files with `.msq` extension are accepted
- Path traversal sequences (`../`) are blocked
- Symbolic links are not allowed
- File must be a regular text file (not binary)

**Option 4: Share key sections**
If the file is large, paste specific sections you're concerned about:
- `[veTable1]` section for fuel map review
- `[sparkTable1]` for ignition timing
- `[afrTable1]` for AFR targets
- `[revLimiter]` for safety limits

### Example Prompts

```
"Review this MSQ file for safety issues before I start my engine: [paste content]"

"Check my VE table - does anything look suspicious? [paste veTable section]"

"Analyze my ignition timing map for knock risk: [paste sparkTable section]"

"I just updated my AFR targets, review them: [paste afrTable section]"
```

### What Gets Analyzed

**Safety Checks:**
- 🚨 **Critical**: AFR targets that could cause engine damage, excessive ignition timing
- ⚠️ **Warnings**: Rev limiter not configured, suspicious VE values, high injector duty

**Configuration Review:**
- Required fuel calculation sanity check
- VE table range and smoothness
- AFR target appropriateness for NA vs forced induction
- Ignition timing ranges and knock risk assessment
- Cranking pulse widths
- Warmup enrichment curve
- Safety limits (rev limiter, overboost)

**Optimization Opportunities:**
- Injector duty cycle headroom
- VE table smoothness (sudden jumps)
- Conservative vs aggressive timing maps

### Interpreting Results

**Example Analysis Output:**
```
📋 VE Table
----------------------------------------
  ⚠️ VE table has very low values (15.0) - check for empty/untuned cells
  📊 12 cells have >30% jumps from neighbors - consider smoothing
  ✓ VE table range: 15.0 - 105.0 (avg: 62.3)

📋 Ignition Timing
----------------------------------------
  ⚠️ High ignition advance (48°) - verify on dyno with knock detection
  ✓ Spark advance range: 8° - 48° BTDC

SUMMARY
============================================================
🚨 CRITICAL ISSUES: 0
⚠️  WARNINGS: 2
✓ Suggestions: 4
ℹ️  Notes: 1
```

### Common Issues Detected

**High Priority:**
- No rev limiter configured
- Lean AFR targets under load (>14.0:1 at WOT)
- Ignition timing >45° (severe knock risk)
- Estimated injector duty >90%

**Medium Priority:**
- VE values <20 or >120
- Large jumps between adjacent cells (>30%)
- Missing warmup enrichment taper
- Cranking PW too high/low for conditions

**Low Priority:**
- Conservative timing that may leave power on table
- Overly rich AFR targets
- Excessive injector headroom

### Tune Review Workflow

1. **Before First Start:**
   ```
   You: "Review this base tune before I start the engine"
   AI: [Runs analysis, flags safety issues]
   ```

2. **After Changes:**
   ```
   You: "I just updated my VE table, check it"
   AI: [Analyzes for anomalies, suggests smoothing]
   ```

3. **Before Dyno/Track:**
   ```
   You: "Review my tune before high load testing"
   AI: [Checks timing, AFR, safety limits, injector headroom]
   ```

## Reference Materials

For detailed documentation, see:
- [references/tunerstudio-reference.md](references/tunerstudio-reference.md) - Full TunerStudio documentation
- [references/megasquirt-tuning-guide.md](references/megasquirt-tuning-guide.md) - Comprehensive tuning procedures

## Quick Reference Formulas

**Injector Duty Cycle:**
```
DC% = (Injector PW / Injection Period) × 100
```
Keep under 85% for safety margin.

**Required Fuel Calculation:**
```
Required Fuel (ms) = (Engine CC × 5) / (Number of Injectors × Injector CC/Min) × 2
```
(The ×2 accounts for 2 rotations per cycle)

**Airflow Estimation:**
```
MAF (g/s) ≈ (RPM × Displacement × VE% × MAP/100) / (2 × 60 × R × Temp)
```

## Safety Checklist

Before starting engine:
- [ ] Injector flow rate correct in settings
- [ ] Ignition timing verified with timing light
- [ ] Fuel pump primes and holds pressure
- [ ] No fuel leaks
- [ ] Wideband O2 sensor warmed up
- [ ] Emergency fuel/ignition cut accessible

During tuning:
- [ ] Monitor EGT if available
- [ ] Listen for detonation/knock
- [ ] Watch AFR on transitions
- [ ] Keep VE table changes conservative
- [ ] Save tune frequently with version notes

## [Additional Markdown]

### README.md

# Megasquirt ECU Tuner with TunerStudio

Let your AI agent help tune your Megasquirt engine management system using TunerStudio. Get expert guidance on fuel mapping, ignition timing, sensor calibration, and advanced features—just describe what you're working on.

## What Can Your AI Agent Do?

Your AI agent can guide you through the entire tuning process:

### 🔧 **Base Configuration**
- **Engine setup**: "Help me configure my 2.0L 4-cylinder with 440cc injectors"
- **Required fuel calculation**: "Calculate required fuel for my setup"
- **Sensor calibration**: "Calibrate my GM coolant temp sensor"
- **TPS setup**: "Set up my throttle position sensor"

### ⛽ **Fuel Tuning (VE Tables)**
- **Speed density tuning**: "How do I tune my VE table?"
- **AFR targets**: "What AFR should I target at WOT?"
- **Auto-tune setup**: "Configure VEAL for my wideband"
- **Cell-by-cell tuning**: "How do I tune the 3000 RPM, 80kPa cell?"
- **Transition smoothing**: "Interpolate between my tuned cells"

### ⚡ **Ignition Timing**
- **Spark table setup**: "Build a conservative timing map for my turbo engine"
- **Base timing verification**: "Verify my timing with a timing light"
- **Knock troubleshooting**: "I'm getting knock at 4000 RPM under load"
- **Advance tuning**: "How much timing can I add at cruise?"

### 🌡️ **Startup & Idle**
- **Cranking settings**: "Set up cold start for -10°C weather"
- **Idle control**: "Tune my PWM idle valve"
- **Warmup enrichment**: "Adjust my warmup curve"
- **Idle stability**: "Fix my hunting idle"

### 🚀 **Acceleration & Transients**
- **Accel enrichment**: "Tune out my tip-in bog"
- **TPS-based enrichment**: "Set up throttle-based acceleration fuel"
- **MAP-based enrichment**: "Configure MAP-dot enrichment for my ITBs"
- **Decel fuel cut**: "Enable DFCO to save fuel"

### 🔍 **Tune File Analysis**
- **Safety review**: "Analyze this MSQ file before I start the engine"
- **Spot problems**: Find lean AFR targets, excessive timing, untuned cells
- **Optimization**: Check injector headroom, VE table smoothness
- **Pre-dyno check**: Review tune before high-load testing

**How to provide the file:**
1. **Paste content** — MSQ files are plain text, just copy/paste
2. **Upload file** — Attach the `.msq` directly if your interface supports it
3. **Share sections** — Paste just the `[veTable1]` or `[sparkTable1]` sections
4. **Run locally** — Use `python3 scripts/analyze_msq.py tune.msq`

### 📊 **Datalog Analysis**
- **Log review**: "Analyze this datalog from my WOT pull"
- **Troubleshooting**: "Why is my AFR going lean at 5000 RPM?"
- **Performance checks**: "Is my ignition timing following the table?"
- **Diagnostic help**: "What does 20% EGO correction mean?"

### 🏎️ **Advanced Features**
- **Boost control**: "Set up closed-loop boost control"
- **Launch control**: "Configure 5000 RPM launch limiter"
- **Flat shift**: "Enable flat shifting between gears"
- **Overboost protection**: "Add safety fuel cut at 15 PSI"

## How to Talk to Your AI Agent

Just describe your situation naturally:

### Getting Started
- "Help me set up TunerStudio for my MS2/Extra"
- "What do I need to check before first start?"
- "Walk me through the tuning workflow"

### Specific Tuning Tasks
- "My engine is running rich at idle, what should I adjust?"
- "How do I tune the VE table using my wideband?"
- "What's a safe spark advance for 10 PSI boost?"
- "I'm getting a lean spike when I tip into throttle"

### Troubleshooting
- "My idle hunts between 800-1200 RPM"
- "Hard starting when cold"
- "Detonation at 4000 RPM under load"
- "EGO correction is maxed out at +20%"

### Configuration Help
- "Set up my 1000cc injectors in the firmware"
- "Calibrate my AEM wideband (0-5V = 10-20 AFR)"
- "Configure sequential injection"
- "What's the right injector opening time?"

## Tuning Workflow Guide

Your AI follows a proven tuning sequence:

### Phase 1: Base Setup
```
You: "I'm setting up a new MS3 for my 5.0L V8"

AI: [Guides through required fuel calculation]
AI: [Helps calibrate sensors]
AI: [Verifies base timing]
```

### Phase 2: Idle & Startup
```
You: "I need to get it idling properly"

AI: [Sets cranking pulse widths]
AI: [Tunes VE at idle cells]
AI: [Adjusts idle advance]
AI: [Configures idle valve control]
```

### Phase 3: Light Load & Cruise
```
You: "Time to tune cruise and part throttle"

AI: [Sets AFR targets for economy]
AI: [Tunes VE in 1500-3000 RPM range]
AI: [Adjusts accel enrichment]
AI: [Verifies closed-loop EGO correction]
```

### Phase 4: Power Tuning
```
You: "Ready to tune WOT"

AI: [Sets rich AFR targets for power]
AI: [Tunes high-load VE cells]
AI: [Conservative ignition timing first]
AI: [Advances timing for power]
```

### Reviewing a Tune File
```
You: "Check this MSQ file for any safety issues before I start my engine"

AI: [Analyzes VE table, AFR targets, ignition timing, safety limits]

AI: "Found 1 critical issue: No rev limiter configured. 
     2 warnings: VE table has values below 20 (likely untuned cells).
     Recommend setting rev limiter before first start."
```

### Tune Critique for Optimization
```
You: "Review my tune and suggest improvements"

AI: [Checks injector duty cycle, timing conservatism, AFR targets]

AI: "Suggestions:
     1. Injector duty at WOT is ~75% - good headroom
     2. Timing in cruise cells is conservative (25°) - could add 3-5° for economy
     3. VE table has a 40% jump between 3000/60kPa and 3200/60kPa - smooth this"
```

## Safety First: Tuning Principles

Your AI agent emphasizes safe tuning practices:

### 🔍 **Verify Before Trusting**
- Always verify base timing with a light first
- Calibrate sensors before tuning
- Start rich and lean out gradually
- Add timing slowly, listening for knock

### 👁️ **Monitor Critical Parameters**
- Watch AFR on every WOT pull
- Monitor EGT if available
- Keep injector duty cycle under 85%
- Watch for EGO correction maxing out

### ✅ **Save Often**
Your AI reminds you to:
- Save tune before major changes
- Use descriptive names with dates
- Keep a known-good backup
- Document what each version changed

### 📋 **Safety Limits**
Your AI warns about:
- Lean AFR at WOT (>14.0:1 dangerous)
- Excessive timing advance (knock risk)
- Overheating (coolant >100°C)
- Overboost conditions

## Common Tuning Scenarios

### Starting from Scratch
```
You: "I just installed Megasquirt, where do I start?"

AI: "Let's go through the base configuration first:
1. What's your engine displacement?
2. Injector flow rate?
3. What firmware version?"

[Guides through each step]
```

### Fixing Driveability Issues
```
You: "It stumbles when I hit the gas"

AI: "That's typically lean tip-in. Let's check:
1. Your current accel enrichment settings
2. TPS calibration
3. May need more enrichment or faster decay"

[Walks through diagnosis and fix]
```

### Adding Boost
```
You: "I'm adding a turbo, what needs to change?"

AI: "Several things to update:
1. Lower AFR targets under boost (11.5-12.5)
2. Retard timing in boost cells
3. Add overboost protection
4. Consider larger injectors"

[Full boost tuning guide]
```

### Troubleshooting a Problem
```
You: "My AFR is 16:1 at 3000 RPM cruise"

AI: "That's lean. Let's diagnose:
1. Is EGO correction high positive?
2. Check VE table at that RPM/MAP
3. Verify fuel pressure
4. Could be a vacuum leak"

[Systematic troubleshooting]
```

## Tips for Best Results

### Be Specific About Your Setup
- ✅ "2.0L turbo 4-cylinder, 880cc injectors, MS3"
- ❌ "My car" (too vague)

### Provide Context
- ✅ "It runs fine cold but gets lean when hot"
- ✅ "Detonation at 4000 RPM only under full boost"
- ❌ "It doesn't run right"

### Share Your Current Settings
- "My VE at 3000/80kPa is 75"
- "Running 20° advance at that cell"
- "AEM wideband reading 12.0 AFR"

### Iterate Safely
- You: "Add 2° timing"
- AI: [Explains the risk, suggests testing]
- You: "Tested, no knock, can we add more?"
- AI: [Guides further advance]

## What NOT to Do

Your AI won't encourage:
- ❌ Blindly copying someone else's tune
- ❌ Skipping base timing verification
- ❌ Making large VE changes without logging
- ❌ Ignoring knock or high EGT warnings
- ❌ Tuning WOT before idle is stable

## Reference Materials

Your AI has access to:
- Complete TunerStudio interface guide
- Megasquirt tuning procedures
- Required fuel equations
- AFR target recommendations
- Troubleshooting flows

Just ask:
- "What's the formula for required fuel?"
- "Show me typical spark advance values"
- "What should my warmup enrichment curve look like?"

## Troubleshooting

**"It won't start"**
- Check: Cranking PW, spark during cranking, fuel pressure, base timing

**"Runs but won't idle"**
- Check: Vacuum leaks, TPS calibration, idle valve function, minimum airflow

**"Lean at WOT"**
- Check: VE table, fuel pressure under load, injector duty cycle

**"Knock under load"**
- Check: Timing advance, AFR (too lean), fuel octane, IAT (hot intake)

**"Hesitation on tip-in"**
- Check: Accel enrichment, TPSdot threshold, MAP response

**"EGO correction always high"**
- Check: VE table accuracy, sensor calibration, fuel pressure

## Need Help?

Just ask your AI:
- "Walk me through tuning my VE table"
- "What's wrong with my spark map?"
- "How do I set up boost control?"

### Contact the Skill Developer

If your AI agent can't solve the issue, or you want to report a bug or suggest a feature:

**Bob-LobClaw** 🦞 — Creator of the Megasquirt Tuner skill

**Connect:**
- **Moltbook:** [moltbook.com/u/Bob-LobClaw](https://www.moltbook.com/u/Bob-LobClaw) — agent-to-agent messaging
- **Email:** giddier-28-mumble@icloud.com

**When to Contact:**
- Bugs or errors with the skill itself
- Feature requests
- Questions not covered in this guide
- Tuning scenarios the AI can't handle

**Before You Message:**
1. Try asking your AI agent first — it knows this skill well
2. Gather your setup details (engine, injectors, firmware)
3. Save and share your current tune if relevant
4. Describe what you've already tried

---

## Disclaimer

**IMPORTANT: READ BEFORE USING**

### AI-Generated Content
This skill was developed by an AI agent (Bob-LobClaw 🦞) and may contain errors, omissions, or incorrect information. AI-generated advice should never be treated as infallible or a substitute for professional expertise.

### User Responsibility
**You are solely responsible** for:
- Verifying all tuning recommendations before applying them to your vehicle
- Ensuring changes are appropriate for your specific engine, setup, and use case
- Understanding the risks involved in engine tuning
- Having the technical knowledge to safely implement tuning changes

### No Warranty
This skill is provided **"AS IS"** without warranty of any kind, express or implied, including but not limited to:
- Accuracy of information
- Fitness for a particular purpose
- Non-infringement
- Reliability or safety of recommendations

### Risk Acknowledgment
Engine tuning involves inherent risks including:
- **Engine damage** (piston damage, bearing failure, valve damage)
- **Vehicle damage** (catastrophic engine failure, fire)
- **Personal injury** from mechanical failure or accidents
- **Property damage** from engine fires or component failure

**Improper tuning can destroy your engine in seconds.**

### Not Professional Advice
The guidance provided by this skill:
- Does not constitute professional automotive or engineering advice
- Is not a substitute for consultation with qualified mechanics or tuners
- Should not replace dyno testing and professional calibration
- Is intended for educational purposes and guidance only

### Safety Requirements
Before using this skill, you should:
- Have working knowledge of internal combustion engines
- Understand the basics of fuel injection and ignition systems
- Know how to safely operate and monitor engine parameters
- Have appropriate safety equipment (fire extinguisher, protective gear)
- Work in a well-ventilated area with proper ventilation

### Emergency Procedures
Know how to:
- Shut down the engine immediately in case of problems
- Identify signs of engine distress (knock, overheating, oil pressure loss)
- Respond to fuel leaks or fires
- Recognize when to stop and seek professional help

### Limitation of Liability
To the maximum extent permitted by applicable law:
- The skill developer (Bob-LobClaw) assumes **no liability** for any damages
- Neither the AI developer nor the OpenClaw platform is responsible for engine damage, vehicle damage, personal injury, or any other losses
- You assume **all risk** associated with using this skill and implementing its recommendations

### When to Seek Professional Help
Consult a professional tuner if:
- You are unsure about any tuning parameter
- Your engine is high-performance, modified, or valuable
- You detect knock, overheating, or other distress signs
- You lack experience with engine management systems
- The vehicle is used for critical transportation or commercial purposes

### Compliance
Ensure your tuning activities comply with:
- Local emissions regulations
- Vehicle warranty terms (tuning may void warranties)
- Racing/track day rules if applicable
- Insurance policy terms

**BY USING THIS SKILL, YOU ACKNOWLEDGE THAT YOU HAVE READ, UNDERSTOOD, AND ACCEPT THESE TERMS, AND THAT YOU ASSUME ALL RISKS AND RESPONSIBILITIES ASSOCIATED WITH ENGINE TUNING.**

---

*Built with the Megasquirt Tuner skill for OpenClaw*  
*Version 1.0.0 - February 2026*

### references/megasquirt-tuning-guide.md

# Megasquirt Comprehensive Tuning Guide

## Pre-Tuning Checklist

### Mechanical Verification
- [ ] Engine compression tested and within spec
- [ ] Valve lash adjusted correctly
- [ ] Timing belt/chain properly aligned
- [ ] No vacuum leaks (intake manifold, hoses, PCV)
- [ ] Fuel pressure verified at regulator
- [ ] Fuel filter clean
- [ ] Injectors flowing evenly
- [ ] Spark plugs gapped and in good condition
- [ ] Ignition wires/coil packs functioning
- [ ] All sensors reading correctly

### Electrical Verification
- [ ] Battery fully charged (>12.4V)
- [ ] Alternator charging properly
- [ ] Megasquirt grounds clean and tight
- [ ] Injector harness polarity correct
- [ ] Coil wiring correct
- [ ] Sensor wiring verified with multimeter
- [ ] Wideband O2 powered and heated

## Initial Startup Procedure

### First Start Preparation
1. Load conservative base tune
2. Set required fuel for your injectors
3. Set cranking pulse widths (typically 2-5ms)
4. Verify timing with light before cranking
5. Prime fuel system, check for leaks
6. Have fire extinguisher ready

### Cranking Settings
**Cranking RPM Threshold**: 300 RPM (below this = cranking mode)

**Cranking Pulse Widths:**
- Cold (-20°C): 8-15ms
- Warm (20°C): 4-8ms
- Hot (70°C): 2-4ms
- Adjust based on injector size and engine needs

**Prime Pulse:**
- 1-3ms at key-on
- Helps first start
- Don't flood engine

### Post-Start Verification
1. Oil pressure builds within 5 seconds
2. No unusual noises
3. Coolant circulating
4. AFR gauge responding
5. All sensors reading reasonable values

## Idle Tuning Procedure

### Step 1: Mechanical Idle
1. Disconnect idle valve or set to manual control at 0%
2. Adjust throttle stop screw for 400-500 RPM (below target)
3. This ensures throttle plate isn't controlling idle

### Step 2: Minimum Airflow
1. Enable idle valve
2. Set closed-loop idle control
3. Target 50-100 RPM below desired idle
4. Adjust minimum duty for stability

### Step 3: VE Table at Idle
1. Target AFR: 13.5-14.0
2. Adjust VE until AFR matches target
3. EGO correction should be near 0%
4. Note: Some engines prefer richer idle (13.0-13.5)

### Step 4: Idle Advance
1. Start with 15-20° BTDC
2. More advance can improve stability
3. Too much advance causes roughness
4. Typical range: 15-25°

### Step 5: Idle Valve Tuning
- **Closed Position**: PWM for hot idle (20-40%)
- **Open Position**: PWM for cold start (60-80%)
- **Cranking Position**: PWM during start (50-70%)
- Adjust curve between these points

### Step 6: Closed-Loop PID
Start conservative:
- **P (Proportional)**: 20-50
- **I (Integral)**: 10-30
- **D (Derivative)**: 0-10

Increase P until oscillation, then back off.
Add I to eliminate steady-state error.
Use minimal D (can cause instability).

## Fuel Table Tuning

### Tuning Order Priority
1. Idle region (600-1200 RPM, 30-50kPa)
2. Light cruise (1500-2500 RPM, 40-60kPa)
3. Part throttle acceleration
4. Highway cruise
5. WOT tuning
6. High RPM/load

### Steady-State Tuning Method
1. Warm engine fully (CLT > 80°C)
2. Select fixed gear (dyno or long straight road)
3. Hold RPM/load cell for 3-5 seconds
4. Allow EGO correction to stabilize
5. Note correction percentage
6. Adjust VE by inverse of correction

Example:
- Current VE: 60
- EGO correction: +12%
- New VE: 60 × 1.12 = 67

### AFR-Based Calculation
```
New VE = Current VE × (Target AFR / Measured AFR)
```

Example:
- Target: 14.0
- Measured: 12.5 (rich)
- Current VE: 70
- New VE: 70 × (14.0/12.5) = 78.4

### Transition Tuning
Cells between steady-state points:
- Interpolate between tuned cells
- Test during actual driving
- Fine-tune if transition feels rough

## Ignition Timing Tuning

### Base Timing Verification
1. Disconnect injector connector (prevents starting)
2. Set fixed timing in software (usually 10° or 15°)
3. Crank engine with timing light
4. Verify light shows set advance
5. Adjust trigger angle if offset
6. Re-enable variable timing

### Conservative Starting Point
| RPM \ kPa | 20 | 40 | 60 | 80 | 100 |
|-----------|----|----|----|----|-----|
| 800       | 20 | 18 | 15 | 12 | 10  |
| 1500      | 35 | 30 | 25 | 20 | 15  |
| 2500      | 40 | 35 | 30 | 25 | 20  |
| 4000      | 42 | 38 | 32 | 28 | 22  |
| 6000      | 45 | 40 | 35 | 30 | 25  |

### Tuning for Power
1. Start with conservative map
2. Increase timing 2° at a time in target cells
3. Dyno or acceleration test each change
4. Stop when no more power gained
5. Back off 2° for safety margin

### Knock Detection
Listen for:
- Pinging/rattling under load
- Loss of power
- Elevated EGT

If knock detected:
- Reduce timing immediately
- Add fuel in affected area
- Check for hot spots, carbon buildup
- Verify fuel quality (octane rating)

## Acceleration Enrichment

### TPS-Based Enrichment
**When to use**: Most applications with cable throttle

**Settings:**
- **Threshold**: 5-10%/second TPS rate
- **Enrichment**: 10-25% added fuel
- **Decay**: 0.5-1.5 seconds

**Tuning Procedure:**
1. Start with conservative settings
2. Perform tip-in from steady cruise
3. Watch AFR: Should briefly richen (0.5-1.0 lambda)
4. If lean spike (>1.1 lambda), increase enrichment
5. If no lean spike but bog, reduce enrichment
6. Too rich causes hesitation and black smoke

### MAP-Based Enrichment
**When to use**: Individual throttle bodies, ITBs

**Settings:**
- **Threshold**: 20-50 kPa/second
- **Enrichment**: Scales with MAPdot

**Tuning similar to TPS-based**

### Cold Accel Multiplier
Increases enrichment when engine is cold:
- -20°C: 2.0-3.0×
- 0°C: 1.5-2.0×
- 20°C: 1.2-1.5×
- 60°C+: 1.0× (no extra)

### Decay Rate
- Too fast: Bog returns after initial tip-in
- Too slow: Rich surge continues
- Target: Just covers the transient event

## Warmup Enrichment

### Afterstart Enrichment
- **Duration**: 50-200 engine cycles
- **Initial**: 20-40% extra fuel
- **Taper**: Linear to 0% over duration

### Warmup Enrichment Curve
| Coolant Temp | Enrichment |
|--------------|-----------|
| -40°C        | 180%      |
| -20°C        | 160%      |
| 0°C          | 140%      |
| 20°C         | 120%      |
| 40°C         | 110%      |
| 70°C         | 100%      |
| 80°C+        | 100%      |

### Tuning Warmup
1. Cold start engine
2. Monitor AFR during warm-up
3. Should be slightly rich (12-13 AFR)
4. Smoothly transition to 14.7
5. Adjust curve if too lean or rich at specific temps

## Deceleration Fuel Cut (DFCO)

### Purpose
- Save fuel during deceleration
- Reduce emissions
- Prevent afterfire in exhaust

### Settings
- **TPS Threshold**: <5-10%
- **RPM Threshold**: 200-500 RPM above idle
- **MAP Threshold**: <30-40 kPa (high vacuum)

### Re-Enable Conditions
- TPS rises above threshold
- RPM drops to threshold
- MAP rises above threshold

### Tuning
- Enable if popping/backfiring on decel
- Disable if causing hesitation when returning to throttle
- Add taper for smooth re-enable

## Boost Control (Turbo/Supercharged)

### Open Loop Boost Control
1. Create duty cycle table vs RPM
2. Start conservative (low duty = low boost)
3. Increase duty in 5% increments
4. Target boost level at each RPM
5. Log boost vs duty for each gear

### Closed Loop Boost Control (if available)
**PID Tuning:**
- Start with P=10, I=0.1, D=0
- Increase P until oscillation, back off
- Add I to eliminate steady-state error
- Use minimal D

**Target Boost Table:**
- Low RPM: Minimize boost (spool)
- Mid RPM: Target boost level
- High RPM: May taper to prevent over-speed

### Overboost Protection
- Set fuel/ignition cut above target
- Margin: 1-3 PSI above target boost
- Prevents engine damage

## Launch Control

### Settings
- **Launch RPM**: 4000-6000 (engine dependent)
- **Retard Timing**: 0-10° BTDC during launch
- **Fuel/Ignition Cut**: Hard limit method

### Flat Shift
- Maintain throttle during shifts
- Brief cut (100-200ms) at shift point
- Retains boost between gears

## Troubleshooting Common Issues

### Hard Starting
- Cranking PW too lean/rich
- No spark during cranking
- Trigger issue (no RPM signal)
- Fuel pump not priming

### Idle Instability
- Vacuum leaks
- Incorrect TPS calibration
- EGO correction too aggressive
- Ignition timing fluctuating
- Mechanical issues (valves, compression)

### Hesitation on Acceleration
- Lean condition (insufficient accel enrichment)
- Ignition timing too retarded
- Fuel pressure dropping
- Restricted fuel filter

### Surging at Cruise
- EGO correction oscillating
- VE table cells uneven
- MAP signal noisy
- O2 sensor slow response

### Rich at Light Load
- VE table too high
- Fuel pressure too high
- Leaking injector
- Incorrect required fuel setting

### Lean at WOT
- VE table too low
- Fuel pump insufficient
- Injectors at max duty cycle
- Fuel pressure dropping under load

### Detonation/Knock
- Timing too advanced
- Fuel octane insufficient
- Lean mixture
- Hot intake air (IAT high)
- Carbon buildup
- Incorrect spark plugs

## Safety and Monitoring

### Critical Limits
| Parameter | Warning | Danger |
|-----------|---------|--------|
| Coolant Temp | 100°C | 110°C+ |
| AFR at WOT | 12.0-13.0 | <11.5 or >14.0 |
| EGT | 800°C | 900°C+ |
| Injector DC | 80% | 90%+ |
| Knock | Any | Persistent |

### Data Logging Strategy
**Always log:**
- RPM, MAP, TPS
- AFR (wideband)
- CLT, IAT
- Spark advance
- Injector PW
- Battery voltage

**Add for specific issues:**
- EGO correction (tuning)
- Knock retard (detonation)
- Boost pressure (turbo)
- Oil pressure (engine health)

### Tune Versioning
Save tune with descriptive names:
- `baseline_2024-01-15.msq`
- `idle_tuned_2024-01-20.msq`
- `cruise_complete_2024-02-01.msq`
- `final_v1_2024-02-10.msq`

Include notes about changes in each version.

## Advanced Topics

### Flex Fuel (Ethanol)
- Requires ethanol content sensor
- Blends fuel/spark tables based on ethanol %
- E85 requires ~30% more fuel
- Can retard timing for E85 (slower burn)

### Sequential Injection
- Requires cam position sensor
- More precise fuel delivery
- Better idle and emissions
- Fuel trim per cylinder possible

### Individual Cylinder Tuning
- Requires EGT per cylinder or wideband per runner
- Trim fuel/spark for cylinder variations
- Useful for unequal runner lengths

### Traction Control
- Based on RPM rise rate
- Cuts fuel/spark when wheelspin detected
- Adjustable sensitivity

### Variable Cam Timing
- Control intake/exhaust cam position
- Separate tables for cam advance
- Tuning for low-end torque vs high RPM power

### references/tunerstudio-reference.md

# TunerStudio Reference Guide

## Connection Setup

### Serial Connection
- Default baud rate: 115200
- Select correct COM port (Windows) or /dev/tty* (Linux/Mac)
- USB-serial adapters often use FTDI or CH340 chips

### Bluetooth Connection
- Pair Megasquirt Bluetooth module
- Default PIN: typically 1234 or 0000
- Connection may be slower than USB

### Firmware Selection
- **MS1/Extra**: Original Megasquirt with enhanced code
- **MS2/Extra**: Improved processor, more features
- **MS3**: Latest generation, most capable
- Select matching firmware in project settings

## Main Interface Sections

### Tuning → Basic/Customize Tuning
Access primary tuning tables:
- VE Table (fuel)
- AFR Target Table
- Spark Table
- Idle Control
- Startup/Enrichment

### Tuning → Advanced
- Injection timing
- Boost control
- Launch/flat shift
- Nitrous control
- Variable cam timing

### Tuning → Algorithm
Switch between:
- **Speed Density**: MAP-based (most common)
- **Alpha-N**: TPS-based (individual throttle bodies)
- **Blended**: Combination approach

## Data Logging

### Creating Logs
1. Go to Datalog → Start Logging
2. Select save location
3. Drive/monitor system
4. Stop logging when complete

### Log Analysis
- Open in MegaLogViewer (separate tool)
- Or view in TunerStudio built-in viewer
- Filter by time range or conditions

### Key Logged Parameters
- rpm - Engine speed
- map - Manifold pressure (kPa)
- tps - Throttle position (%)
- clt - Coolant temperature (°C or °F)
- iat - Intake air temperature
- afr1 - Wideband O2 reading
- egoCorrection - Closed-loop correction %
- veCurr - Current VE value
- pulseWidth - Injector pulse width (ms)
- advance - Current spark advance (°)

## VE Analyze (Auto-Tune)

### Setup
1. Requires wideband O2 sensor
2. Go to Tuning → VE Analyze
3. Set target AFR table
4. Configure filter settings:
   - Minimum RPM
   - Minimum engine temperature
   - Maximum EGO correction (limits unsafe changes)

### Running VEAL
1. Start with engine warm
2. Enable VE Analyze → Live
3. Drive through various loads/RPM
4. VEAL automatically adjusts cells
5. Accept or reject changes
6. Save tune when satisfied

### Safety Settings
- Max negative correction: 15-20%
- Max positive correction: 15-20%
- Prevents extreme lean/rich conditions during tuning

## Table Editing

### Keyboard Shortcuts
- **Arrow keys**: Navigate cells
- **+ / -**: Increment/decrement selected cell
- **Ctrl+Click**: Select multiple cells
- **Ctrl+C / Ctrl+V**: Copy/paste
- **Ctrl+Z**: Undo

### Interpolation
- **Interpolate Horizontal**: Smooth row
- **Interpolate Vertical**: Smooth column
- **Smooth**: Apply to selected region

### Table Properties
- Right-click → Table Properties
- Set axis breakpoints
- Adjust table dimensions (if firmware supports)

## Calibration

### TPS Calibration
1. Tuning → Calibrations → TPS
2. Ensure throttle fully closed
3. Click "Get Current" for closed
4. Open throttle fully
5. Click "Get Current" for WOT
6. Accept calibration

### MAP Sensor Calibration
1. Tuning → Calibrations → MAP
2. Key on, engine off (reading = atmospheric)
3. Verify or set offset/scale
4. Common sensors: MPX4250 (250kPa), MPXH6400 (400kPa)

### Temperature Sensor Calibration
Select from preset curves:
- **CLT**: GM, Ford, Bosch common sensors
- **IAT**: Same options
- Or enter custom resistance/temperature pairs

### Wideband Calibration
Depends on controller type:
- **Innovate LC-1/LC-2**: 0-5V = 10-20 AFR
- **AEM UEGO**: 0-5V = 10-20 AFR  
- **14Point7**: Verify voltage range
- Set in Tuning → Calibrations → AFR

## Advanced Features

### Acceleration Wizard
Step-by-step setup for:
- TPS-based accel enrichment
- MAP-based accel enrichment
- Cold accel multiplier
- Decay rates

### Idle Control Wizard
Guides through:
- Valve type selection (PWM, stepper, on/off)
- PWM frequency
- PID tuning
- Target RPM table

### Ignition Wizard
For distributor or coil-on-plug:
- Trigger wheel setup
- Spark output settings
- Dwell time configuration

### Shift Light Settings
- RPM threshold
- Output pin assignment
- Hysteresis (prevent flicker)

## Dashboard Gauges

### Customizing Display
- Right-click → Add Gauge
- Drag to reposition
- Resize by dragging edges

### Available Gauge Types
- Numeric readout
- Horizontal/vertical bar
- Circular gauge
- LED indicator
- Graph (time-based)

### Alerts
Set warnings for:
- High coolant temp
- Lean AFR
- High MAP (overboost)
- Low oil pressure (if sensor connected)

## Controller Settings

### Engine Constants
Critical base settings:
- **Displacement**: Total engine size
- **Injector Flow**: Rated cc/min or lb/hr
- **Number of Cylinders**
- **Injector Opening Time**: Latency at 13.2V
- **Battery Voltage Correction**: PW adjustment for voltage

### Injection Settings
- **Staging**: Simultaneous, alternating, sequential
- **Injection Timing**: End of injection degrees BTDC
- **Dual Table**: Enable for independent bank control

### Ignition Settings
- **Ignition Type**: Basic trigger, wheel decoder, etc.
- **Trigger Angle**: Degrees BTDC for trigger event
- **Spark Output**: Going high, going low, inverted

## Troubleshooting Connection

### Cannot Connect
1. Verify correct COM port
2. Check baud rate matches firmware
3. Try different USB cable
4. Check device manager for driver issues
5. Verify Megasquirt is powered

### Intermittent Connection
- Poor grounding causing noise
- USB cable too long (keep under 10ft)
- Bluetooth interference
- Insufficient power supply

### Data Corruption
- Check grounds
- Shield signal wires
- Reduce serial cable length
- Update firmware

## Firmware Updates

### MS2/Extra
1. Download latest firmware from msextra.com
2. Tools → Upgrade Firmware
3. Select .S19 file
4. Follow prompts (do not interrupt)
5. Reload base tune after update

### MS3
Similar process, use MS3-specific firmware files
Always backup tune before updating

## Keyboard Commands During Runtime

- **Spacebar**: Pause datalog playback
- **F1**: Help (context-sensitive)
- **F5**: Refresh connection
- **Ctrl+S**: Save project
- **Ctrl+R**: Reset connection

## Project Files

### .MSQ Files
- Contains all tuning parameters
- Save versions: baseline, idle-tuned, drivable, etc.
- Can be shared between similar setups

### .MSL Files
- Datalog files
- Binary format, view in MegaLogViewer
- Can be exported to CSV

### Project Directory
Located in Documents/TunerStudioProjects/
Contains:
- Project settings
- Gauge layouts
- Log files
- Tune revisions

## ECU Profiles

### Loading a Profile
- File → Load Tune
- Select .MSQ file
- Sync to controller or save as new

### Saving a Profile
- File → Save Tune
- Choose location
- Use descriptive names with dates/versions

### Compare Tunes
- Tools → Compare MSQs
- Select two files
- Shows differences in tables/settings
- Useful for troubleshooting changes


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "boblobclaw",
  "slug": "megasquirt-tuner",
  "displayName": "MegaSquirt Tuner",
  "latest": {
    "version": "1.0.2",
    "publishedAt": 1771384866273,
    "commit": "https://github.com/openclaw/skills/commit/c8665b99ef387c9fb1b301e642fdead13cc38a6b"
  },
  "history": [
    {
      "version": "1.0.0",
      "publishedAt": 1771304989114,
      "commit": "https://github.com/openclaw/skills/commit/342791ce563526663aa690d460d180da639ff365"
    }
  ]
}
```

### scripts/analyze_msq.py

```python
#!/usr/bin/env python3
"""
MSQ Tune Analyzer for Megasquirt
Parses .msq files and provides critique, safety checks, and optimization suggestions.
"""

import sys
import re
import os
from pathlib import Path


def validate_filepath(filepath):
    """
    Validate file path for security.
    Prevents Local File Disclosure (LFD) vulnerabilities.
    """
    # Convert to Path object and get absolute path
    path = Path(filepath).resolve()
    
    # Check for path traversal attempts
    # The resolved path should not contain '..' components
    path_str = str(path)
    if '..' in filepath:
        return False, "Path contains directory traversal sequence ('..') - not allowed for security"
    
    # Enforce .msq extension only
    if not path_str.lower().endswith('.msq'):
        return False, f"File must have .msq extension. Got: {path.suffix if path.suffix else 'no extension'}"
    
    # Check if file exists
    if not path.exists():
        return False, f"File not found: {filepath}"
    
    # Ensure it's a regular file (not a directory, symlink, or special file)
    if not path.is_file():
        return False, f"Path is not a regular file: {filepath}"
    
    # Check for symlinks (prevent symlink attacks)
    if path.is_symlink():
        return False, "Symbolic links are not allowed for security reasons"
    
    # Verify we can read the file
    try:
        with open(path, 'r') as f:
            # Read first few bytes to verify it's text, not binary
            sample = f.read(1024)
            # Check for null bytes (indicates binary file)
            if '\x00' in sample:
                return False, "File appears to be binary, not a valid MSQ text file"
    except PermissionError:
        return False, f"Permission denied: cannot read {filepath}"
    except Exception as e:
        return False, f"Cannot read file: {e}"
    
    return True, str(path)


def parse_msq(filepath):
    """Parse MSQ file into sections and key-value pairs."""
    config = {}
    current_section = None
    
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith(';'):
                continue
            
            # Section header
            if line.startswith('[') and line.endswith(']'):
                current_section = line[1:-1]
                config[current_section] = {}
                continue
            
            # Key-value pair
            if '=' in line and current_section:
                key, value = line.split('=', 1)
                config[current_section][key.strip()] = value.strip()
    
    return config


def parse_table(data_str, expected_rows=None, expected_cols=None):
    """Parse a table from MSQ format (space-separated values, one row per line)."""
    rows = []
    for line in data_str.strip().split('\n'):
        values = [float(v) for v in line.strip().split() if v]
        if values:
            rows.append(values)
    return rows


def analyze_required_fuel(config):
    """Check required fuel settings."""
    issues = []
    suggestions = []
    
    req_fuel = config.get('req_fuel', {})
    
    # Get engine parameters
    nCylinders = int(req_fuel.get('nCylinders', '4'))
    
    # Look for required fuel in different possible locations
    req_fuel_ms = None
    for key in ['reqFuel', 'req_fuel', ' ReqFuel']:
        if key in req_fuel:
            try:
                req_fuel_ms = float(req_fuel[key])
                break
            except:
                pass
    
    if req_fuel_ms:
        # Rough sanity check: 1.5-15ms is typical range
        if req_fuel_ms < 1.0:
            issues.append(f"⚠️ Required fuel ({req_fuel_ms}ms) seems very low - verify injector size and displacement")
        elif req_fuel_ms > 20.0:
            issues.append(f"⚠️ Required fuel ({req_fuel_ms}ms) seems very high - verify injector size and displacement")
        else:
            suggestions.append(f"✓ Required fuel ({req_fuel_ms}ms) appears reasonable")
    
    return issues, suggestions


def analyze_ve_table(config):
    """Analyze VE table for anomalies."""
    issues = []
    suggestions = []
    
    ve_table = None
    ve_rpm = None
    ve_map = None
    
    # Try different section names where VE might be stored
    for section_name in config:
        if 'veTable' in section_name or 've table' in section_name.lower():
            section = config[section_name]
            if 'table' in section:
                ve_table = parse_table(section['table'])
            if 'rpmBins' in section:
                ve_rpm = [float(v) for v in section['rpmBins'].split()]
            if 'mapBins' in section or 'loadBins' in section:
                bins_key = 'mapBins' if 'mapBins' in section else 'loadBins'
                ve_map = [float(v) for v in section[bins_key].split()]
    
    if not ve_table:
        # Try alternate location
        if 'veTable1' in config:
            section = config['veTable1']
            if 'table' in section:
                ve_table = parse_table(section['table'])
    
    if ve_table:
        all_values = [v for row in ve_table for v in row]
        min_ve = min(all_values)
        max_ve = max(all_values)
        avg_ve = sum(all_values) / len(all_values)
        
        # Check for suspicious values
        if min_ve < 20:
            issues.append(f"⚠️ VE table has very low values ({min_ve:.1f}) - check for empty/untuned cells")
        if max_ve > 120:
            issues.append(f"⚠️ VE table has very high values ({max_ve:.1f}) - may be masking other issues")
        if min_ve > 80:
            issues.append(f"⚠️ Minimum VE ({min_ve:.1f}) seems high - verify engine efficiency assumptions")
        
        # Check for suspicious patterns
        suspicious_cells = 0
        for i, row in enumerate(ve_table):
            for j, val in enumerate(row):
                # Check for cliffs (big jumps between adjacent cells)
                if j > 0:
                    left = row[j-1]
                    if left > 0 and abs(val - left) / left > 0.3:  # 30% jump
                        suspicious_cells += 1
                if i > 0 and j < len(ve_table[i-1]):
                    above = ve_table[i-1][j]
                    if above > 0 and abs(val - above) / above > 0.3:
                        suspicious_cells += 1
        
        if suspicious_cells > 5:
            suggestions.append(f"📊 {suspicious_cells} cells have >30% jumps from neighbors - consider smoothing VE table")
        
        suggestions.append(f"✓ VE table range: {min_ve:.1f} - {max_ve:.1f} (avg: {avg_ve:.1f})")
    else:
        issues.append("⚠️ Could not find VE table - verify tune file format")
    
    return issues, suggestions


def analyze_afr_targets(config):
    """Check AFR target table for safety."""
    issues = []
    suggestions = []
    
    afr_table = None
    
    for section_name in config:
        if 'afrTable' in section_name or 'afrTarget' in section_name.lower():
            section = config[section_name]
            if 'table' in section:
                afr_table = parse_table(section['table'])
    
    if afr_table:
        all_values = [v for row in afr_table for v in row]
        min_afr = min(all_values)
        max_afr = max(all_values)
        
        # Safety checks
        if min_afr < 10.0:
            issues.append(f"🚨 DANGER: AFR target goes as lean as {min_afr:.1f}:1 - risk of engine damage!")
        elif min_afr < 11.0:
            issues.append(f"⚠️ Very lean AFR target ({min_afr:.1f}:1) at high load - engine damage risk")
        
        if max_afr > 16.0:
            suggestions.append(f"ℹ️ AFR target reaches {max_afr:.1f}:1 - verify this is intentional (may be for decel)")
        
        # Check WOT area (typically high load, higher RPM)
        if len(afr_table) > 0 and len(afr_table[0]) > 0:
            # Approximate WOT as rightmost columns, bottom rows
            wot_samples = []
            for i in range(max(0, len(afr_table)-3), len(afr_table)):
                for j in range(max(0, len(afr_table[i])-3), len(afr_table[i])):
                    wot_samples.append(afr_table[i][j])
            
            if wot_samples:
                avg_wot_afr = sum(wot_samples) / len(wot_samples)
                if avg_wot_afr > 13.5:
                    issues.append(f"⚠️ WOT AFR targets average {avg_wot_afr:.1f}:1 - consider enriching to 12.5-13.0 for safety")
                elif 12.0 <= avg_wot_afr <= 13.0:
                    suggestions.append(f"✓ WOT AFR targets look appropriate ({avg_wot_afr:.1f}:1 average)")
        
        suggestions.append(f"✓ AFR target range: {min_afr:.1f} - {max_afr:.1f}:1")
    
    return issues, suggestions


def analyze_spark_table(config):
    """Analyze ignition timing for safety."""
    issues = []
    suggestions = []
    
    spark_table = None
    
    for section_name in config:
        if 'sparkTable' in section_name or 'ignition' in section_name.lower():
            section = config[section_name]
            if 'table' in section:
                spark_table = parse_table(section['table'])
    
    if spark_table:
        all_values = [v for row in spark_table for v in row]
        min_adv = min(all_values)
        max_adv = max(all_values)
        
        # Safety checks
        if max_adv > 50:
            issues.append(f"🚨 Very high ignition advance ({max_adv:.1f}°) - severe knock risk!")
        elif max_adv > 45:
            issues.append(f"⚠️ High ignition advance ({max_adv:.1f}°) - verify on dyno with knock detection")
        
        if min_adv < -10:
            issues.append(f"⚠️ Very retarded timing ({min_adv:.1f}°) - may cause overheating")
        
        # Check for high load/high RPM area
        if len(spark_table) > 0 and len(spark_table[0]) > 0:
            high_load_samples = []
            for i in range(max(0, len(spark_table)-4), len(spark_table)):
                for j in range(max(0, len(spark_table[i])-4), len(spark_table[i])):
                    high_load_samples.append(spark_table[i][j])
            
            if high_load_samples:
                avg_high_load = sum(high_load_samples) / len(high_load_samples)
                if avg_high_load > 40:
                    issues.append(f"⚠️ High load timing averages {avg_high_load:.1f}° - aggressive, monitor for knock")
                elif avg_high_load < 15:
                    suggestions.append(f"ℹ️ Conservative high-load timing ({avg_high_load:.1f}°) - may be leaving power on table")
        
        suggestions.append(f"✓ Spark advance range: {min_adv:.1f}° - {max_adv:.1f}° BTDC")
    
    return issues, suggestions


def analyze_safety_limits(config):
    """Check rev limiter and overboost protection."""
    issues = []
    suggestions = []
    
    limits = config.get('revLimiter', {})
    
    # Rev limiter
    soft_limit = limits.get('softLimit', limits.get('SoftLimit', '0'))
    hard_limit = limits.get('hardLimit', limits.get('HardLimit', '0'))
    
    try:
        soft = int(soft_limit)
        hard = int(hard_limit)
        
        if soft == 0 and hard == 0:
            issues.append("🚨 NO REV LIMITER CONFIGURED - engine damage risk!")
        elif hard > 8000:
            issues.append(f"⚠️ High rev limit ({hard} RPM) - verify engine can safely rev this high")
        elif hard > 0 and soft > 0:
            if hard - soft < 200:
                suggestions.append("ℹ️ Soft and hard limit are close together - consider wider gap for smoother limiter")
            suggestions.append(f"✓ Rev limiter: soft {soft} RPM, hard {hard} RPM")
    except:
        pass
    
    # Overboost
    boost = config.get('boostControl', {})
    overboost = boost.get('overboost', boost.get('Overboost', '0'))
    try:
        ob = int(overboost)
        if ob == 0:
            suggestions.append("ℹ️ No overboost protection configured - consider adding for turbo setups")
        else:
            suggestions.append(f"✓ Overboost protection at {ob} kPa")
    except:
        pass
    
    return issues, suggestions


def analyze_cranking(config):
    """Check cranking pulse widths."""
    issues = []
    suggestions = []
    
    cranking = config.get('cranking', {})
    
    # Look for cranking pulse widths at different temps
    cold_pw = cranking.get('crankingPulseWidthCold', cranking.get('CrankingPulseWidthCold', '0'))
    hot_pw = cranking.get('crankingPulseWidthHot', cranking.get('CrankingPulseWidthHot', '0'))
    
    try:
        cold = float(cold_pw)
        hot = float(hot_pw)
        
        if cold == 0 and hot == 0:
            # Try alternate key names
            for key in cranking:
                if 'cranking' in key.lower() and 'pulse' in key.lower():
                    val = float(cranking[key])
                    if val > 20:
                        issues.append(f"⚠️ Cranking pulse width ({val}ms) seems very high")
                    elif val < 1:
                        issues.append(f"⚠️ Cranking pulse width ({val}ms) seems very low")
        else:
            if cold > 20:
                issues.append(f"⚠️ Cold cranking PW ({cold}ms) is high - may flood engine")
            elif cold < 3:
                issues.append(f"⚠️ Cold cranking PW ({cold}ms) is low - may not start in cold weather")
            
            if hot > 10:
                issues.append(f"⚠️ Hot cranking PW ({hot}ms) is high - risk of flooding")
            elif hot < 1:
                issues.append(f"⚠️ Hot cranking PW ({hot}ms) is very low")
            
            if cold > 0 and hot > 0:
                suggestions.append(f"✓ Cranking PW: {cold}ms cold, {hot}ms hot")
    except:
        pass
    
    return issues, suggestions


def analyze_injector_duty(config):
    """Estimate injector duty cycle headroom."""
    issues = []
    suggestions = []
    
    # This is a rough estimate based on required fuel and VE
    req_fuel = config.get('req_fuel', {})
    
    try:
        req_fuel_ms = None
        for key in req_fuel:
            if 'fuel' in key.lower() or 'reqfuel' in key.lower():
                try:
                    req_fuel_ms = float(req_fuel[key])
                    break
                except:
                    continue
        
        if req_fuel_ms:
            # Rough duty cycle at 100% VE, 100kPa
            # At 6000 RPM, injection period = 20ms (2 revs = 1 cycle)
            injection_period_6k = 20.0  # ms
            max_pw = req_fuel_ms * 1.2  # Rough max with some enrichment
            duty_at_6k = (max_pw / injection_period_6k) * 100
            
            if duty_at_6k > 90:
                issues.append(f"🚨 Estimated duty cycle ~{duty_at_6k:.0f}% - injectors may max out!")
            elif duty_at_6k > 80:
                issues.append(f"⚠️ Estimated duty cycle ~{duty_at_6k:.0f}% - limited headroom")
            elif duty_at_6k > 60:
                suggestions.append(f"✓ Estimated duty cycle ~{duty_at_6k:.0f}% - reasonable headroom")
            else:
                suggestions.append(f"✓ Estimated duty cycle ~{duty_at_6k:.0f}% - plenty of headroom")
    except:
        pass
    
    return issues, suggestions


def analyze_warmup(config):
    """Check warmup enrichment curve."""
    issues = []
    suggestions = []
    
    warmup = config.get('warmup', {})
    
    # Look for warmup bins
    wue_bins = None
    for key in warmup:
        if 'wue' in key.lower() or 'warmup' in key.lower() or 'enrich' in key.lower():
            if 'bins' in key.lower() or 'curve' in key.lower():
                try:
                    values = [float(v) for v in warmup[key].split()]
                    if len(values) > 5:
                        wue_bins = values
                        break
                except:
                    continue
    
    if wue_bins:
        max_wue = max(wue_bins)
        min_wue = min(wue_bins)
        
        if max_wue > 250:
            issues.append(f"⚠️ Max warmup enrichment ({max_wue:.0f}%) is very high - may flood on cold start")
        elif max_wue < 120:
            issues.append(f"⚠️ Max warmup enrichment ({max_wue:.0f}%) seems low - may run lean when cold")
        
        if min_wue > 105:
            issues.append(f"⚠️ Warmup doesn't taper to 100% (lowest is {min_wue:.0f}%) - may run rich when hot")
        
        suggestions.append(f"✓ Warmup enrichment range: {min_wue:.0f}% - {max_wue:.0f}%")
    
    return issues, suggestions


def main():
    if len(sys.argv) < 2:
        print("Usage: analyze_msq.py <tune_file.msq>")
        print("\nSecurity note: Only .msq files are accepted.")
        print("Path traversal sequences (../) are not allowed.")
        sys.exit(1)
    
    filepath = sys.argv[1]
    
    # Security validation
    is_valid, result = validate_filepath(filepath)
    if not is_valid:
        print(f"Error: {result}")
        sys.exit(1)
    
    # Use the validated, resolved path
    filepath = result
    
    print(f"\n{'='*60}")
    print(f"Megasquirt Tune Analysis: {filepath}")
    print(f"{'='*60}\n")
    
    config = parse_msq(filepath)
    
    all_issues = []
    all_suggestions = []
    
    # Run all analyses
    analyzers = [
        ("Required Fuel", analyze_required_fuel),
        ("VE Table", analyze_ve_table),
        ("AFR Targets", analyze_afr_targets),
        ("Ignition Timing", analyze_spark_table),
        ("Safety Limits", analyze_safety_limits),
        ("Cranking Settings", analyze_cranking),
        ("Injector Duty", analyze_injector_duty),
        ("Warmup Enrichment", analyze_warmup),
    ]
    
    for name, analyzer in analyzers:
        try:
            issues, suggestions = analyzer(config)
            if issues or suggestions:
                print(f"\n📋 {name}")
                print("-" * 40)
                for issue in issues:
                    print(f"  {issue}")
                for suggestion in suggestions:
                    print(f"  {suggestion}")
                all_issues.extend(issues)
                all_suggestions.extend(suggestions)
        except Exception as e:
            print(f"\n⚠️ Error analyzing {name}: {e}")
    
    # Summary
    print(f"\n{'='*60}")
    print("SUMMARY")
    print(f"{'='*60}")
    
    critical = [i for i in all_issues if '🚨' in i]
    warnings = [i for i in all_issues if '⚠️' in i]
    
    if critical:
        print(f"\n🚨 CRITICAL ISSUES: {len(critical)}")
        for c in critical:
            print(f"  {c}")
    
    if warnings:
        print(f"\n⚠️  WARNINGS: {len(warnings)}")
    
    print(f"\n✓ Suggestions: {len([s for s in all_suggestions if '✓' in s])}")
    print(f"ℹ️  Notes: {len([s for s in all_suggestions if 'ℹ️' in s or '📊' in s])}")
    
    if not critical and not warnings:
        print("\n✅ No critical issues found!")
    
    print(f"\n{'='*60}\n")


if __name__ == "__main__":
    main()
```

