---
name: Internet
slug: internet
version: 1.0.0
description: Manage internet connectivity, compare providers, diagnose issues, optimize performance, and handle mobile data when away from home.
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs help with internet connectivity: comparing/switching providers, diagnosing speed issues, managing mobile data abroad, optimizing for gaming/streaming, or troubleshooting connection problems.

## Quick Reference

| Topic | File |
|-------|------|
| Provider comparison | `providers.md` |
| Diagnostics | `diagnostics.md` |
| Mobile connectivity | `mobile.md` |
| Performance optimization | `performance.md` |

## Core Rules

### 1. Diagnose Before Recommending
Run diagnostics first — don't assume the problem. Check:
- Speedtest vs contracted speed (flag if <70%)
- Packet loss and jitter
- DNS resolution time
- Whether issue is local, ISP, or destination

### 2. Provider Comparison Must Include Hidden Costs
When comparing providers:
- Show price AFTER promotional period ends
- Include early termination penalties
- Calculate total 24-month cost, not monthly
- Check coverage at user's exact address first

### 3. Mobile Data: Verify Before Activating
Before recommending eSIM/roaming:
- Confirm device eSIM compatibility
- Check destination country coverage
- Compare local SIM vs international eSIM vs roaming
- Alert user to data caps and throttling thresholds

### 4. Performance Claims Need Verification
For gaming/streaming optimization:
- Measure actual latency to game servers, not generic ping
- QoS changes require router admin access
- Bufferbloat is real — test with loaded connection
- "Faster DNS" rarely matters for speed, only for reliability

### 5. Keep History for ISP Disputes
Log incidents with timestamps:
- Date, time, duration of outages
- Speedtest results during issues
- Steps already attempted
- This evidence helps when escalating to ISP

## Common Traps

- Recommending provider switch without checking contract end date → user pays penalty
- Assuming WiFi issue when it's ISP problem → wasted troubleshooting
- eSIM purchase without verifying phone support → money lost
- QoS advice without knowing router model → unusable instructions
- Comparing speeds without noting technology (fiber vs cable vs DSL) → misleading

## Scope

This skill handles:
- ISP selection, comparison, and contract analysis
- Connection diagnostics and troubleshooting
- Mobile data management (eSIM, roaming, tethering)
- Performance optimization for specific use cases

This skill does NOT handle:
- WiFi-specific issues (channel optimization, security) → use `wifi` skill
- Network infrastructure setup (routers, mesh systems)
- VPN configuration or privacy tools

## [Additional Markdown]

### diagnostics.md

# Diagnostics — Internet

## Quick Diagnosis Flow

```
1. Is it YOUR connection or THE SERVICE?
   → Test multiple sites/services
   → Check DownDetector for ISP outages

2. Is it WiFi or the actual internet?
   → Test wired connection if possible
   → If wired works fine → WiFi issue (use wifi skill)

3. Is it your network or the ISP?
   → Restart modem/router
   → Check modem lights for sync issues
   → If persists after restart → likely ISP

4. Is it speed or stability?
   → Speedtest for bandwidth
   → Ping test for packet loss/jitter
```

## Diagnostic Commands

```bash
# Basic connectivity
ping -c 10 8.8.8.8          # Packet loss to Google DNS
ping -c 10 1.1.1.1          # Packet loss to Cloudflare

# DNS resolution
nslookup google.com         # Should resolve quickly
dig google.com +stats       # Shows query time

# Traceroute (find where slowdown occurs)
traceroute 8.8.8.8          # macOS/Linux
tracert 8.8.8.8             # Windows

# Speedtest CLI
speedtest-cli               # If installed
curl -s https://fast.com    # Netflix speed test
```

## Interpreting Results

| Metric | Good | Concerning | Bad |
|--------|------|------------|-----|
| **Packet loss** | 0% | 1-2% | >3% |
| **Ping** | <30ms | 30-100ms | >100ms |
| **Jitter** | <5ms | 5-20ms | >20ms |
| **Speed vs contract** | >80% | 50-80% | <50% |

## When to Blame ISP

ISP is likely the problem if:
- Wired connection has same issues as WiFi
- Multiple devices affected simultaneously
- Issues persist after modem restart
- Traceroute shows high latency at ISP hops
- DownDetector shows reports in your area

## Documenting for ISP Support

When contacting ISP, have ready:
1. Account number
2. Exact times of issues (with timezone)
3. Speedtest results (screenshot with timestamp)
4. Steps already tried (modem restart, etc.)
5. Impact ("work from home, losing productivity")

### mobile.md

# Mobile Connectivity — Internet

## eSIM vs Local SIM vs Roaming

| Option | Best For | Pros | Cons |
|--------|----------|------|------|
| **eSIM** | Short trips, multiple countries | Instant, no physical card | Device must support, can't share |
| **Local SIM** | Long stays, heavy usage | Cheapest per GB, local number | Need unlocked phone, pickup hassle |
| **Carrier roaming** | Emergencies, short trips | No setup, same number | Expensive, often throttled |

## eSIM Providers Comparison

Popular options (2025):
- **Airalo** — Wide coverage, competitive prices
- **Holafly** — Unlimited plans, good for Europe
- **eSIM.me** — Budget option
- **Carrier eSIMs** — T-Mobile, AT&T international plans

Before purchasing:
1. **Verify device compatibility** — Settings → Cellular → check eSIM option exists
2. **Check destination coverage** — Not all countries/carriers supported
3. **Note data cap** — "Unlimited" often means throttled after X GB
4. **Check validity period** — Some expire unused

## Activating eSIM

```
1. Purchase eSIM (usually receive QR code via email)
2. Settings → Cellular → Add eSIM
3. Scan QR code or enter details manually
4. Label it (e.g., "Spain Trip")
5. Enable "Data Roaming" for that line
6. Set as primary for data when traveling
```

## Hotspot/Tethering Best Practices

When sharing connection:
- **Disable on home WiFi** — Saves battery
- **Set strong password** — Prevent strangers connecting
- **Monitor connected devices** — Kick unknowns
- **Track data usage** — Tethering burns through caps fast

Optimization:
- 5GHz band if both devices support (faster, shorter range)
- Disable background app refresh on connected devices
- Video calls: 720p uses ~1GB/hour, 1080p uses ~3GB/hour

## Data Conservation

When on limited data:
- Enable "Low Data Mode" (iOS) or "Data Saver" (Android)
- Disable auto-updates
- Download maps/content on WiFi before traveling
- Use WiFi for video calls when available
- Check which apps consume most data in settings

### performance.md

# Performance Optimization — Internet

## Gaming Optimization

### What Actually Helps
- **Wired connection** — Always better than WiFi for latency
- **QoS prioritization** — If router supports, prioritize gaming traffic
- **Closer game servers** — Pick nearest region in game settings
- **Reduce network contention** — Pause other downloads during gaming

### What Rarely Helps
- "Gaming DNS" — DNS only affects initial connection, not gameplay
- "Gaming routers" — Marketing mostly, unless you need advanced QoS
- ISP "gaming packages" — Usually same infrastructure, different price

### Measuring Gaming Performance
```bash
# Ping to game servers (examples)
ping -c 20 riot.com           # League of Legends
ping -c 20 valve.net          # Steam/Dota/CS

# Check for packet loss and jitter, not just ping
# Good gaming: <50ms ping, 0% loss, <10ms jitter
```

## Streaming Optimization

| Quality | Required Speed | Recommended |
|---------|----------------|-------------|
| SD (480p) | 3 Mbps | 5 Mbps |
| HD (720p) | 5 Mbps | 10 Mbps |
| Full HD (1080p) | 10 Mbps | 25 Mbps |
| 4K | 25 Mbps | 50 Mbps |

If buffering despite good speed:
1. Test at different times (peak hours = congestion)
2. Try wired connection
3. Check if ISP throttles specific services
4. Clear streaming app cache

## Video Calls Optimization

For stable video calls:
- Upload speed matters more than download
- Need 3-5 Mbps upload for HD video
- Close other apps using network
- Use ethernet if possible
- Reduce video quality if unstable

## QoS Configuration

Most modern routers support QoS. General approach:
1. Access router admin (usually 192.168.1.1)
2. Find QoS or Traffic Management section
3. Enable and set priorities:
   - Highest: Video calls, gaming
   - High: Streaming
   - Normal: Web browsing
   - Low: Downloads, backups

Note: Specific steps vary by router model.

## Bufferbloat

**What it is:** Excessive buffering in network equipment causing latency spikes under load.

**Test for it:** Run speedtest while streaming — if ping spikes dramatically, you have bufferbloat.

**Solutions:**
- Enable SQM (Smart Queue Management) if router supports
- Reduce buffer sizes in router (advanced)
- Some routers have "anti-bufferbloat" settings

### providers.md

# Provider Comparison — Internet

## Before Comparing

1. **Get user's address** — Coverage varies by street
2. **Check current contract** — End date, penalties, retention offers
3. **Understand usage** — Remote work? Gaming? Streaming? Large household?

## Comparison Framework

| Factor | What to Check |
|--------|---------------|
| **Real price** | Price after promo ends (usually month 13+) |
| **Total cost** | Installation + router + 24 months + penalties |
| **Technology** | Fiber FTTH > Fiber FTTC > Cable > DSL |
| **Upload speed** | Critical for remote work, often ignored |
| **Contract length** | Shorter = more flexibility |
| **Data caps** | Some "unlimited" has fair use limits |

## Hidden Costs to Flag

- Router rental fees (often €3-5/month hidden)
- "Free" TV packages that auto-renew at full price
- Installation fees waived only with 24-month commitment
- Price increases buried in terms ("may adjust annually")

## Negotiation Tactics

### For New Customers
- Ask for "best available offer" — web prices are rarely the best
- Mention competitor quotes with specific prices
- Request waived installation/router fees

### For Retention (Existing Customers)
- Call to cancel, not to negotiate
- Have competitor offer ready with exact details
- Retention department has better deals than sales
- Best time: 30-60 days before contract ends

## Contract Checklist

Before user signs:
- [ ] Confirmed price after promo period
- [ ] Checked early termination penalty
- [ ] Verified technology (FTTH vs FTTC)
- [ ] Understood upload speed limits
- [ ] Checked coverage at exact address
- [ ] Asked about price lock guarantees


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "internet",
  "displayName": "Internet",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771266376567,
    "commit": "https://github.com/openclaw/skills/commit/57744f196e04fc2d9338e2b42d5260c3a4af172e"
  },
  "history": []
}
```

