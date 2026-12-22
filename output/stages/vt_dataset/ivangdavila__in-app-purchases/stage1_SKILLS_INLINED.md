---
name: In-App Purchases
slug: in-app-purchases
version: 1.0.0
description: Implement in-app purchases and subscriptions across iOS, Android, and Flutter with RevenueCat, paywalls, receipt validation, and subscription analytics.
metadata: {"clawdbot":{"emoji":"💳","requires":{"bins":[]},"os":["linux","darwin","win32"]}}
---

## When to Use

User needs to implement in-app purchases, subscriptions, paywalls, or monetization flows. Agent handles native APIs (StoreKit 2, Google Play Billing), cross-platform SDKs (RevenueCat, Adapty, Qonversion), paywall design, server verification, and subscription analytics.

## Quick Reference

| Topic | File |
|-------|------|
| iOS StoreKit 2 | `storekit.md` |
| Android Billing | `google-play.md` |
| Flutter packages | `flutter.md` |
| RevenueCat SDK | `revenuecat.md` |
| Platform comparison | `platforms.md` |
| Server verification | `server.md` |
| Paywall design | `paywalls.md` |
| Subscription metrics | `analytics.md` |
| Testing & sandbox | `testing.md` |

## Core Rules

### 1. Choose Your Architecture
| Approach | When to Use | Tradeoff |
|----------|-------------|----------|
| Native only | Single platform, full control | More code, no cross-platform sync |
| RevenueCat/Adapty | Cross-platform, fast launch | 1-2% fee, dependency |
| Hybrid | Native + own backend | Full control, more work |

### 2. Platform SDKs (Managed)
| Platform | Pricing | Best For |
|----------|---------|----------|
| RevenueCat | Free <$2.5k MTR, then 1% | Most apps, best docs |
| Adapty | Free <$10k MTR, then 0.6% | Cost-conscious, A/B paywalls |
| Qonversion | Free <$10k MTR, then 3% | Simple setup |
| Superwall | Paywall-focused | Paywall A/B only |
| Glassfy | Free <$10k, then 0.5% | Budget option |

### 3. Product Types
| Type | iOS | Android | Use Case |
|------|-----|---------|----------|
| Consumable | ✅ | ✅ | Credits, coins, lives |
| Non-consumable | ✅ | ✅ | Unlock feature forever |
| Auto-renewable | ✅ | ✅ | Subscriptions |
| Non-renewing | ✅ | ❌ | Season pass, time-limited |

### 4. Server Verification is Non-Negotiable
Never trust client-side validation alone:
- iOS: App Store Server API with JWS verification
- Android: Google Play Developer API
- RevenueCat: Webhooks + REST API

### 5. Handle All Transaction States
| State | Action |
|-------|--------|
| Purchased | Verify → grant → finish |
| Pending | Wait, show pending UI |
| Failed | Show error, don't grant |
| Deferred | Wait for parental approval |
| Refunded | Revoke immediately |
| Grace period | Limited access, prompt payment |
| Billing retry | Maintain access during retry |

### 6. Subscription Lifecycle Events
Must handle all of these (native or via webhooks):
- INITIAL_PURCHASE → grant access
- RENEWAL → extend access
- CANCELLATION → mark will-expire
- EXPIRATION → revoke access
- BILLING_ISSUE → prompt to update payment
- GRACE_PERIOD → limited access window
- PRICE_INCREASE → consent required (iOS)
- REFUND → revoke + flag user
- UPGRADE/DOWNGRADE → prorate

### 7. Restore Purchases Always
Required by App Store guidelines:
- Prominent restore button
- Works for logged-out users
- Handles family sharing (iOS)
- Cross-device sync

### 8. Paywall Best Practices
See `paywalls.md` for detailed patterns:
- Show value before price
- Anchor pricing (3 options, highlight middle)
- Free trial prominent
- Social proof if available
- A/B test everything

### 9. Testing Strategy
| Environment | iOS | Android |
|-------------|-----|---------|
| Dev/Debug | StoreKit Config file | License testers |
| Sandbox | Sandbox accounts | Internal testing |
| Production | Real accounts | Production |

Sandbox subscription times:
- 1 week → 3 minutes
- 1 month → 5 minutes
- 1 year → 1 hour

### 10. App Store Guidelines
- No external payment links (anti-steering)
- Must use IAP for digital goods
- Physical goods/services can use Stripe
- Reader apps have exceptions
- 15-30% commission applies

## Common Traps

- Testing with real money → use sandbox/test accounts
- Not finishing transactions → auto-refund (Android 3 days)
- Hardcoding prices → always fetch from store (regional pricing)
- Missing transaction observer → lose purchases made outside app
- No server verification → trivially bypassable
- Ignoring grace period → users churn when they could recover
- Poor paywall UX → kills conversion regardless of price
- Not tracking metrics → can't optimize what you don't measure
- Forgetting restore button → App Store rejection
- Not handling family sharing → confused users

## [Additional Markdown]

### analytics.md

# Subscription Analytics — Metrics & Tracking

## Core Metrics

### Revenue Metrics

| Metric | Definition | Formula |
|--------|------------|---------|
| MRR | Monthly Recurring Revenue | Sum of all monthly subscription value |
| ARR | Annual Recurring Revenue | MRR × 12 |
| MTR | Monthly Tracked Revenue | Platform-specific (for pricing tiers) |
| ARPU | Average Revenue Per User | Revenue / Active Users |
| ARPPU | Average Revenue Per Paying User | Revenue / Paying Users |
| LTV | Lifetime Value | ARPU × Average Lifespan (months) |

### Growth Metrics

| Metric | Definition | Formula |
|--------|------------|---------|
| New MRR | MRR from new subscribers | Sum of first subscriptions |
| Expansion MRR | MRR from upgrades | Upgrade revenue increase |
| Contraction MRR | MRR lost to downgrades | Downgrade revenue decrease |
| Churned MRR | MRR lost to cancellations | Cancelled subscription value |
| Net MRR | Monthly MRR change | New + Expansion - Contraction - Churned |

### Conversion Metrics

| Metric | Definition | Target |
|--------|------------|--------|
| Install → Trial | Trial starts / Installs | 10-30% |
| Trial → Paid | Paid / Trial starts | 40-70% |
| Install → Paid | Paid / Installs | 2-10% |
| Paywall → Trial | Trials / Paywall views | 15-40% |
| Overall conversion | Subscribers / Installs | 2-5% |

### Retention Metrics

| Metric | Definition | Healthy |
|--------|------------|---------|
| Day 1 retention | Users active day after install | >40% |
| Day 7 retention | Users active 7 days after | >20% |
| Day 30 retention | Users active 30 days after | >10% |
| Monthly churn | Churned / Start of month subscribers | <5% |
| Annual retention | 1 - Annual churn | >70% |

## LTV Calculation

### Simple LTV
```
LTV = ARPU × Average Customer Lifespan

Example:
- ARPU: $5/month
- Average lifespan: 8 months
- LTV: $40
```

### LTV with Churn
```
LTV = ARPU / Monthly Churn Rate

Example:
- ARPU: $5/month
- Monthly churn: 10%
- LTV: $5 / 0.10 = $50
```

### LTV by Cohort
Track LTV for each signup cohort:
```
Jan cohort: $35 average LTV at month 12
Feb cohort: $42 average LTV at month 12
→ Feb improvements working
```

## Churn Analysis

### Types of Churn

| Type | Cause | Action |
|------|-------|--------|
| Voluntary | User cancels | Win-back campaigns |
| Involuntary | Payment fails | Dunning, grace period |
| Implicit | Trial expires | Onboarding improvement |

### Churn Reasons (Track These)
```
- Found alternative
- Too expensive
- Not using enough
- Missing features
- Technical issues
- Just trying out
```

Collect via cancellation survey.

### Reducing Churn

1. **Grace period** - Don't revoke immediately
2. **Dunning** - Retry failed payments
3. **Win-back** - Email churned users with offer
4. **Annual upsell** - Lower churn than monthly
5. **Engagement** - Push notifications, emails
6. **Value reminders** - "You saved 10 hours this month"

## Dashboard Setup

### RevenueCat Charts
Built-in dashboard shows:
- Active subscribers
- MRR over time
- Trial conversion
- Churn rate
- Revenue by product

### Custom Analytics

Track events:
```swift
// Track paywall view
Analytics.log("paywall_viewed", params: [
    "placement": "onboarding",
    "offering": offerings.current?.identifier
])

// Track trial start
Analytics.log("trial_started", params: [
    "product_id": package.storeProduct.productIdentifier,
    "price": package.storeProduct.price
])

// Track conversion
Analytics.log("subscription_started", params: [
    "product_id": productId,
    "is_trial_conversion": wasInTrial,
    "ltv_estimate": estimatedLTV
])
```

## Cohort Analysis

Track by signup date:
```
         | Month 1 | Month 2 | Month 3 | Month 6 | Month 12
---------|---------|---------|---------|---------|----------
Jan 2024 |   100%  |   80%   |   70%   |   55%   |   45%
Feb 2024 |   100%  |   85%   |   75%   |   60%   |    -
Mar 2024 |   100%  |   82%   |   72%   |    -    |    -
```

Look for:
- Improving cohorts = product improvements working
- Seasonal patterns = plan marketing
- Drop-off points = fix onboarding/value

## SQL Queries

### Active Subscribers
```sql
SELECT COUNT(DISTINCT user_id) as active_subscribers
FROM subscriptions
WHERE status = 'active'
  AND (expires_at IS NULL OR expires_at > NOW());
```

### MRR Calculation
```sql
SELECT 
  DATE_TRUNC('month', created_at) as month,
  SUM(CASE 
    WHEN billing_period = 'monthly' THEN price
    WHEN billing_period = 'yearly' THEN price / 12
    ELSE 0
  END) as mrr
FROM subscriptions
WHERE status = 'active'
GROUP BY 1
ORDER BY 1;
```

### Churn Rate
```sql
WITH monthly_counts AS (
  SELECT
    DATE_TRUNC('month', churned_at) as month,
    COUNT(*) as churned,
    LAG(COUNT(*)) OVER (ORDER BY DATE_TRUNC('month', churned_at)) as prev_active
  FROM subscriptions
  WHERE churned_at IS NOT NULL
  GROUP BY 1
)
SELECT 
  month,
  churned::float / NULLIF(prev_active, 0) as churn_rate
FROM monthly_counts;
```

### Trial Conversion by Source
```sql
SELECT 
  acquisition_source,
  COUNT(*) as trials,
  COUNT(CASE WHEN converted_at IS NOT NULL THEN 1 END) as conversions,
  COUNT(CASE WHEN converted_at IS NOT NULL THEN 1 END)::float / COUNT(*) as rate
FROM trials
GROUP BY 1
ORDER BY rate DESC;
```

## Reporting Template

### Weekly Report
```
WEEK OF [DATE]

Revenue:
- MRR: $XX,XXX (+X%)
- New subscribers: XXX
- Churned: XX
- Net new: XXX

Conversion:
- Paywall views: X,XXX
- Trial starts: XXX (XX%)
- Conversions: XX (XX%)

Health:
- Day 7 retention: XX%
- Trial-to-paid: XX%
- Avg time to convert: X.X days
```

### Monthly Report
Add:
- Cohort analysis
- LTV trends
- Churn by reason
- A/B test results
- Product roadmap impact

## Integration Points

| Platform | Integration |
|----------|-------------|
| RevenueCat | Native dashboard + Charts |
| Amplitude | RevenueCat integration |
| Mixpanel | RevenueCat integration |
| Firebase | Manual event logging |
| Custom | Webhooks → your DB |

```javascript
// Webhook to data warehouse
app.post('/revenuecat/webhook', async (req, res) => {
  await db.events.insert({
    event_type: req.body.type,
    user_id: req.body.app_user_id,
    product_id: req.body.product_id,
    price: req.body.price,
    currency: req.body.currency,
    timestamp: new Date(req.body.event_timestamp_ms)
  });
  res.sendStatus(200);
});
```

### flutter.md

# Flutter In-App Purchases

## Package Options

| Package | Use Case |
|---------|----------|
| `in_app_purchase` | Official Flutter plugin, full control |
| `purchases_flutter` | RevenueCat SDK, managed backend |

## in_app_purchase (Official)

### Setup

```yaml
# pubspec.yaml
dependencies:
  in_app_purchase: ^3.1.0
```

iOS: No additional setup required.

Android: Add billing permission (usually auto-included).

### Initialize

```dart
import 'package:in_app_purchase/in_app_purchase.dart';

class IAPService {
  final InAppPurchase _iap = InAppPurchase.instance;
  StreamSubscription<List<PurchaseDetails>>? _subscription;
  
  Future<void> initialize() async {
    final available = await _iap.isAvailable();
    if (!available) return;
    
    _subscription = _iap.purchaseStream.listen(_onPurchaseUpdate);
  }
  
  void dispose() {
    _subscription?.cancel();
  }
}
```

### Fetch Products

```dart
Future<List<ProductDetails>> fetchProducts(Set<String> productIds) async {
  final response = await _iap.queryProductDetails(productIds);
  
  if (response.notFoundIDs.isNotEmpty) {
    debugPrint('Products not found: ${response.notFoundIDs}');
  }
  
  return response.productDetails;
}
```

### Purchase

```dart
Future<bool> purchase(ProductDetails product) async {
  final purchaseParam = PurchaseParam(productDetails: product);
  
  if (product.id.contains('subscription')) {
    return await _iap.buyNonConsumable(purchaseParam: purchaseParam);
  } else {
    return await _iap.buyConsumable(purchaseParam: purchaseParam);
  }
}
```

### Handle Updates

```dart
void _onPurchaseUpdate(List<PurchaseDetails> purchases) {
  for (final purchase in purchases) {
    switch (purchase.status) {
      case PurchaseStatus.purchased:
      case PurchaseStatus.restored:
        _verifyAndDeliver(purchase);
        break;
      case PurchaseStatus.pending:
        // Show pending UI
        break;
      case PurchaseStatus.error:
        _handleError(purchase.error!);
        break;
      case PurchaseStatus.canceled:
        // User cancelled
        break;
    }
  }
}

Future<void> _verifyAndDeliver(PurchaseDetails purchase) async {
  // Verify on your server
  final verified = await _verifyOnServer(purchase);
  
  if (verified) {
    // Grant entitlement
    await _grantEntitlement(purchase.productID);
  }
  
  // Complete the purchase
  if (purchase.pendingCompletePurchase) {
    await _iap.completePurchase(purchase);
  }
}
```

### Restore Purchases

```dart
Future<void> restorePurchases() async {
  await _iap.restorePurchases();
  // Results come through purchaseStream
}
```

## RevenueCat (purchases_flutter)

### Setup

```yaml
dependencies:
  purchases_flutter: ^6.0.0
```

### Initialize

```dart
import 'package:purchases_flutter/purchases_flutter.dart';

Future<void> initRevenueCat() async {
  await Purchases.setLogLevel(LogLevel.debug);
  
  PurchasesConfiguration config;
  if (Platform.isIOS) {
    config = PurchasesConfiguration('appl_your_ios_key');
  } else {
    config = PurchasesConfiguration('goog_your_android_key');
  }
  
  await Purchases.configure(config);
}
```

### Fetch Offerings

```dart
Future<Offerings?> fetchOfferings() async {
  try {
    return await Purchases.getOfferings();
  } catch (e) {
    debugPrint('Error fetching offerings: $e');
    return null;
  }
}

// Usage
final offerings = await fetchOfferings();
final currentOffering = offerings?.current;
final packages = currentOffering?.availablePackages;
```

### Purchase

```dart
Future<CustomerInfo?> purchase(Package package) async {
  try {
    final result = await Purchases.purchasePackage(package);
    return result;
  } on PlatformException catch (e) {
    final errorCode = PurchasesErrorHelper.getErrorCode(e);
    if (errorCode != PurchasesErrorCode.purchaseCancelledError) {
      // Handle error
    }
    return null;
  }
}
```

### Check Entitlements

```dart
Future<bool> hasAccess(String entitlementId) async {
  final customerInfo = await Purchases.getCustomerInfo();
  return customerInfo.entitlements.all[entitlementId]?.isActive ?? false;
}
```

### Restore

```dart
Future<CustomerInfo> restorePurchases() async {
  return await Purchases.restorePurchases();
}
```

## Platform-Specific Gotchas

### iOS
- Test with StoreKit Configuration file in Xcode
- Sandbox subscriptions renew every 5 minutes
- Need to handle `SKPaymentTransactionObserver` on native side if mixing

### Android
- Use `flutter clean` after modifying billing setup
- Test with license testing accounts in Play Console
- Handle pending purchases (3D Secure prompts)

## Common Issues

| Issue | Platform | Fix |
|-------|----------|-----|
| Products empty | Both | Verify product IDs match store exactly |
| Purchase hangs | Both | Ensure `completePurchase()` is called |
| Restore fails | iOS | Check sandbox account signed in |
| "Already owned" | Android | Call `completePurchase()` on consumables |

### google-play.md

# Google Play Billing — Android In-App Purchases

## Setup

```kotlin
// build.gradle
implementation("com.android.billingclient:billing-ktx:7.0.0")
```

```kotlin
class BillingManager(private val context: Context) {
    private val purchasesUpdatedListener = PurchasesUpdatedListener { result, purchases ->
        when (result.responseCode) {
            BillingClient.BillingResponseCode.OK -> purchases?.forEach { handlePurchase(it) }
            BillingClient.BillingResponseCode.USER_CANCELED -> { /* Handle cancel */ }
            else -> { /* Handle error */ }
        }
    }
    
    private val billingClient = BillingClient.newBuilder(context)
        .setListener(purchasesUpdatedListener)
        .enablePendingPurchases()
        .build()
}
```

## Connection

```kotlin
suspend fun connect(): Boolean = suspendCoroutine { continuation ->
    billingClient.startConnection(object : BillingClientStateListener {
        override fun onBillingSetupFinished(result: BillingResult) {
            continuation.resume(result.responseCode == BillingClient.BillingResponseCode.OK)
        }
        override fun onBillingServiceDisconnected() {
            // Retry connection
        }
    })
}
```

## Query Products

```kotlin
suspend fun queryProducts(productIds: List<String>, type: ProductType): List<ProductDetails> {
    val params = QueryProductDetailsParams.newBuilder()
        .setProductList(productIds.map { id ->
            QueryProductDetailsParams.Product.newBuilder()
                .setProductId(id)
                .setProductType(type.value)
                .build()
        })
        .build()
    
    val result = billingClient.queryProductDetails(params)
    return result.productDetailsList ?: emptyList()
}

enum class ProductType(val value: String) {
    INAPP(BillingClient.ProductType.INAPP),
    SUBS(BillingClient.ProductType.SUBS)
}
```

## Purchase Flow

```kotlin
fun launchPurchase(activity: Activity, productDetails: ProductDetails, offerToken: String? = null) {
    val productDetailsParams = BillingFlowParams.ProductDetailsParams.newBuilder()
        .setProductDetails(productDetails)
        .apply { offerToken?.let { setOfferToken(it) } }
        .build()
    
    val flowParams = BillingFlowParams.newBuilder()
        .setProductDetailsParamsList(listOf(productDetailsParams))
        .build()
    
    billingClient.launchBillingFlow(activity, flowParams)
}
```

## Handle Purchase

```kotlin
private fun handlePurchase(purchase: Purchase) {
    when (purchase.purchaseState) {
        Purchase.PurchaseState.PURCHASED -> {
            // Verify on server first
            verifyOnServer(purchase.purchaseToken) { verified ->
                if (verified) {
                    grantEntitlement(purchase.products)
                    acknowledgePurchase(purchase)
                }
            }
        }
        Purchase.PurchaseState.PENDING -> {
            // Don't grant access yet - payment pending (3D Secure, etc.)
        }
    }
}

private suspend fun acknowledgePurchase(purchase: Purchase) {
    if (!purchase.isAcknowledged) {
        val params = AcknowledgePurchaseParams.newBuilder()
            .setPurchaseToken(purchase.purchaseToken)
            .build()
        billingClient.acknowledgePurchase(params)
    }
}
```

## Consume Purchase (Consumables)

```kotlin
private suspend fun consumePurchase(purchase: Purchase) {
    val params = ConsumeParams.newBuilder()
        .setPurchaseToken(purchase.purchaseToken)
        .build()
    billingClient.consumePurchase(params)
}
```

## Restore Purchases

```kotlin
suspend fun restorePurchases() {
    // Query INAPP
    val inappResult = billingClient.queryPurchasesAsync(
        QueryPurchasesParams.newBuilder()
            .setProductType(BillingClient.ProductType.INAPP)
            .build()
    )
    
    // Query SUBS
    val subsResult = billingClient.queryPurchasesAsync(
        QueryPurchasesParams.newBuilder()
            .setProductType(BillingClient.ProductType.SUBS)
            .build()
    )
    
    inappResult.purchasesList.forEach { handlePurchase(it) }
    subsResult.purchasesList.forEach { handlePurchase(it) }
}
```

## Server Verification

```kotlin
// Send purchaseToken to your server
// Server verifies with Google Play Developer API:
// GET https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{package}/purchases/products/{productId}/tokens/{token}

data class ServerVerificationRequest(
    val purchaseToken: String,
    val productId: String,
    val packageName: String
)
```

## Subscription Pricing

```kotlin
fun getSubscriptionPrice(productDetails: ProductDetails): String? {
    return productDetails.subscriptionOfferDetails?.firstOrNull()
        ?.pricingPhases?.pricingPhaseList?.firstOrNull()
        ?.formattedPrice
}
```

## Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| Auto-refund after 3 days | Purchase not acknowledged | Call acknowledgePurchase() |
| Products not found | Wrong product type | Use INAPP for one-time, SUBS for subscriptions |
| "Item already owned" | Consumable not consumed | Call consumePurchase() |
| Pending purchase stuck | 3D Secure incomplete | Handle PENDING state, wait for completion |

### paywalls.md

# Paywall Design — Conversion Patterns

## Paywall Anatomy

```
┌─────────────────────────────────┐
│         [Close Button]     X    │
│                                 │
│          🎯 HEADLINE           │
│     Value proposition           │
│                                 │
│    ┌─────────────────────┐     │
│    │  Feature bullets     │     │
│    │  ✓ Benefit 1        │     │
│    │  ✓ Benefit 2        │     │
│    │  ✓ Benefit 3        │     │
│    └─────────────────────┘     │
│                                 │
│    ┌─────────────────────┐     │
│    │  $4.99/month        │     │
│    └─────────────────────┘     │
│    ┌─────────────────────┐     │
│    │  $29.99/year ✨     │ ← Best value
│    │  SAVE 50%           │     │
│    └─────────────────────┘     │
│                                 │
│    [ Start Free Trial ]         │
│                                 │
│    Restore · Terms · Privacy    │
└─────────────────────────────────┘
```

## High-Converting Patterns

### 1. Anchoring (3-Tier Pricing)
Show 3 options, highlight the middle one:

```
Weekly $2.99     ← Decoy (expensive per month)
Monthly $4.99    ← Target (highlighted, "Best Value")
Annual $29.99    ← Anchor (shows big savings)
```

Why it works: Weekly makes monthly seem reasonable. Annual shows commitment.

### 2. Trial First, Price Second
```
✅ "Start your 7-day free trial"
   After trial: $4.99/month

❌ "$4.99/month with 7-day free trial"
```

Lead with free. Price is secondary.

### 3. Social Proof
```
⭐⭐⭐⭐⭐ "Life-changing app!" - @user
"Used by 500,000+ people"
"Featured in App Store"
```

Numbers + testimonials + authority.

### 4. Loss Aversion
```
"Don't lose your progress"
"Keep your streak alive"
"Unlock what you've already built"
```

Works after user has invested time.

### 5. Scarcity/Urgency (Use Carefully)
```
"50% off - Today only"
"Limited time offer"
```

⚠️ Don't fake scarcity. Apple/Google can reject.

## Layout Patterns

### Soft Paywall
User can dismiss, shown periodically:
- After X free uses
- After completing onboarding
- After hitting a limit

```swift
// RevenueCat
PaywallView(displayCloseButton: true)
```

### Hard Paywall
Blocks feature until purchase:
- Premium features
- Content behind wall
- Usage limits exceeded

```swift
PaywallView(displayCloseButton: false)
```

### Hybrid (Freemium)
Free tier with paid upgrades:
- Free: 5 items
- Premium: Unlimited
- Show upgrade inline, not blocking

## Copy That Converts

### Headlines
```
✅ "Unlock your full potential"     ← Aspirational
✅ "Never lose a workout again"     ← Problem-solving
✅ "Join 1M+ members"               ← Social proof

❌ "Subscribe to Premium"           ← Boring
❌ "Pay for more features"          ← Transactional
```

### Feature Lists
Benefits over features:
```
✅ "Save 10 hours per week"         ← Outcome
❌ "Unlimited exports"              ← Feature

✅ "Access anywhere, anytime"       ← Freedom
❌ "Cloud sync enabled"             ← Technical
```

### CTA Buttons
```
✅ "Start Free Trial"
✅ "Try Premium Free"
✅ "Continue" (if trial is default)

❌ "Subscribe"
❌ "Buy Now"
❌ "Pay $4.99"
```

## A/B Testing

Test these elements (in order of impact):
1. **Price points** - $4.99 vs $5.99 vs $3.99
2. **Trial length** - 3 days vs 7 days vs 14 days
3. **Number of options** - 2 vs 3 packages
4. **Headline copy** - Benefit vs feature-focused
5. **CTA copy** - "Start Free" vs "Try Premium"
6. **Layout** - Features above/below pricing
7. **Social proof** - With/without testimonials

### RevenueCat Experiments
```swift
// Set up in dashboard, SDK handles rest
let offerings = try await Purchases.shared.offerings()
// Returns experiment variant automatically
```

### Adapty A/B
```swift
// Visual paywall builder with built-in A/B
let paywall = try await Adapty.getPaywall(placementId: "onboarding")
// paywall.variationId tells you which variant
```

## Platform-Specific Guidelines

### iOS
- Must have restore button
- Can't mention competing platforms
- Price must be clear before purchase
- Terms/Privacy links required
- No "free" if it auto-renews

### Android
- Must show subscription terms
- Cancellation info required
- Play Store handles price display
- Grace period handling expected

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Showing paywall too early | Wait until user sees value |
| Price as main focus | Lead with benefits |
| Single price option | Use 3-tier anchoring |
| Boring CTA | Action-oriented copy |
| No trial | Always offer trial |
| Hidden restore | Prominent restore button |
| Wall of text | Scannable bullet points |
| No social proof | Add ratings, testimonials |
| Same paywall everywhere | Context-aware paywalls |
| Not testing | A/B test continuously |

## Paywall Triggers

When to show:
```
GOOD TRIGGERS:
- After onboarding completion
- After first value moment
- When hitting free limit
- When requesting premium feature
- After X days of use

BAD TRIGGERS:
- Immediately on first open
- Mid-task interruption
- Multiple times per session
- Before user sees any value
```

## Metrics to Track

| Metric | Formula | Target |
|--------|---------|--------|
| Paywall view rate | Views / DAU | >20% |
| Trial start rate | Trials / Views | >30% |
| Trial conversion | Paid / Trials | >50% |
| Overall conversion | Paid / Views | >5% |

## Code: Custom Paywall (SwiftUI)

```swift
struct PaywallView: View {
    @State private var packages: [Package] = []
    @State private var selectedPackage: Package?
    
    var body: some View {
        VStack(spacing: 20) {
            // Headline
            Text("Unlock Premium")
                .font(.largeTitle.bold())
            
            // Features
            FeatureList()
            
            // Packages
            ForEach(packages, id: \.identifier) { package in
                PackageButton(
                    package: package,
                    isSelected: selectedPackage?.identifier == package.identifier
                ) {
                    selectedPackage = package
                }
            }
            
            // CTA
            Button("Start Free Trial") {
                purchase(selectedPackage)
            }
            .buttonStyle(.prominent)
            
            // Footer
            HStack {
                Button("Restore") { restore() }
                Link("Terms", destination: termsURL)
                Link("Privacy", destination: privacyURL)
            }
            .font(.caption)
        }
        .task {
            packages = await loadPackages()
            selectedPackage = packages.first { $0.identifier == "annual" }
        }
    }
}
```

### platforms.md

# Platform Comparison — IAP Services

## Overview

| Platform | Pricing | Best For |
|----------|---------|----------|
| RevenueCat | Free <$2.5k MTR, 1% after | Most apps, best ecosystem |
| Adapty | Free <$10k MTR, 0.6% after | A/B paywalls, cost-conscious |
| Qonversion | Free <$10k MTR, 3% after | Simple needs |
| Superwall | Custom pricing | Paywall-only optimization |
| Glassfy | Free <$10k MTR, 0.5% after | Budget apps |
| Native only | Free | Full control, single platform |

MTR = Monthly Tracked Revenue

## RevenueCat

**Pros:**
- Best documentation in the industry
- Largest community, most Stack Overflow answers
- Native paywall UI components
- Experiments (A/B testing)
- Customer Center for subscription management
- Integrations: Amplitude, Mixpanel, Segment, etc.

**Cons:**
- 1% fee adds up at scale ($10k MTR = $100/month)
- Paywall customization limited without custom UI

**Best for:** Most apps. Start here unless you have specific needs.

```swift
// Setup - 3 lines
Purchases.configure(withAPIKey: "appl_xxx")
let offerings = try await Purchases.shared.offerings()
let customerInfo = try await Purchases.shared.purchase(package: package)
```

## Adapty

**Pros:**
- Lower fees (0.6% vs RevenueCat's 1%)
- Powerful paywall builder (visual editor)
- Built-in A/B testing for paywalls
- Remote paywall configuration (no app update needed)
- Higher free tier ($10k vs $2.5k)

**Cons:**
- Smaller community
- Documentation not as polished
- Fewer integrations

**Best for:** Apps focused on paywall optimization, cost-sensitive.

```swift
// Setup
Adapty.activate("public_sdk_key")

// Fetch paywall
let paywall = try await Adapty.getPaywall(placementId: "onboarding")

// Native UI
let config = try await Adapty.getViewConfiguration(forPaywall: paywall)
let paywallController = try AdaptyUI.paywallController(for: paywall, viewConfiguration: config)
present(paywallController, animated: true)
```

## Qonversion

**Pros:**
- Simple API
- Free tier up to $10k MTR
- Automation rules (win-back campaigns)

**Cons:**
- Highest percentage fee (3%)
- Less feature-rich
- Smaller ecosystem

**Best for:** Simple subscription apps that won't scale past $10k MTR.

```swift
// Setup
Qonversion.initWithConfig(.init(projectKey: "xxx", launchMode: .subscriptionManagement))

// Purchase
let permissions = try await Qonversion.shared().purchaseProduct(product)
```

## Superwall

**Pros:**
- Best-in-class paywall builder
- Advanced A/B testing
- Analytics focused on conversion
- Works alongside other SDKs

**Cons:**
- Paywall-only (not full IAP management)
- Need separate receipt validation
- Custom pricing

**Best for:** Apps with existing IAP that want better paywalls.

```swift
// Setup (works with RevenueCat or native)
Superwall.configure(apiKey: "xxx")

// Trigger paywall
Superwall.shared.register(event: "campaign_trigger") {
  // Paywall was shown
}
```

## Glassfy

**Pros:**
- Lowest fees (0.5%)
- Generous free tier
- Server-side subscription management

**Cons:**
- Smallest community
- Fewer features than RevenueCat
- Limited paywall tools

**Best for:** Budget-conscious apps, indie developers.

## Native Only

**Pros:**
- No fees
- Full control
- No vendor lock-in

**Cons:**
- More code to write
- Handle receipt validation yourself
- No cross-platform sync
- Build own analytics

**Best for:** Single platform apps with engineering resources.

## Decision Framework

```
Start here:
│
├─ Do you need cross-platform sync?
│  ├─ YES → RevenueCat or Adapty
│  └─ NO → Native or any
│
├─ Is paywall optimization critical?
│  ├─ YES → Adapty or Superwall
│  └─ NO → RevenueCat
│
├─ Will you exceed $10k MTR?
│  ├─ YES → RevenueCat (better ecosystem at scale)
│  └─ NO → Adapty or Glassfy (lower costs)
│
└─ Do you have engineering resources?
   ├─ YES → Native possible
   └─ NO → RevenueCat (best docs)
```

## Migration Between Platforms

All platforms support import from others:

```
RevenueCat → Export subscriber list
↓
Adapty → Import via CSV or API
```

Key considerations:
- Transaction history transfers
- Entitlement mapping
- User ID linking
- Grace period during transition

## Feature Comparison

| Feature | RevenueCat | Adapty | Qonversion | Superwall |
|---------|------------|--------|------------|-----------|
| iOS SDK | ✅ | ✅ | ✅ | ✅ |
| Android SDK | ✅ | ✅ | ✅ | ✅ |
| Flutter SDK | ✅ | ✅ | ✅ | ✅ |
| React Native | ✅ | ✅ | ✅ | ✅ |
| Web SDK | ✅ | ✅ | ❌ | ❌ |
| Receipt validation | ✅ | ✅ | ✅ | ❌ |
| Webhooks | ✅ | ✅ | ✅ | ✅ |
| REST API | ✅ | ✅ | ✅ | ✅ |
| Native paywalls | ✅ | ✅ | ❌ | ✅ |
| Visual paywall builder | ⚠️ Basic | ✅ | ❌ | ✅ |
| A/B experiments | ✅ | ✅ | ✅ | ✅ |
| Promo codes | ✅ | ✅ | ✅ | ❌ |
| Integrations | 30+ | 15+ | 10+ | 10+ |
| Customer Center | ✅ | ❌ | ❌ | ❌ |

## Pricing Calculator

At different MTR levels:

| MTR | RevenueCat | Adapty | Qonversion | Glassfy |
|-----|------------|--------|------------|---------|
| $5k | Free | Free | Free | Free |
| $10k | $75 | Free | Free | Free |
| $25k | $225 | $90 | $450 | $75 |
| $50k | $475 | $240 | $1,200 | $200 |
| $100k | $975 | $540 | $2,700 | $450 |

*RevenueCat: 1% over $2.5k. Adapty: 0.6% over $10k. Qonversion: 3% over $10k. Glassfy: 0.5% over $10k.*

### revenuecat.md

# RevenueCat — Cross-Platform Subscriptions

## Why RevenueCat

- Single SDK for iOS, Android, Flutter, React Native, web
- Server-side receipt validation handled
- Cross-platform entitlement sync
- Built-in analytics dashboard
- Webhooks for server events
- Free up to $2.5k MTR, then 1%

## Setup

### iOS

```swift
import RevenueCat

func application(_ application: UIApplication,
                 didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    Purchases.logLevel = .debug
    Purchases.configure(withAPIKey: "appl_your_api_key")
    return true
}
```

### Android

```kotlin
// Application class
class App : Application() {
    override fun onCreate() {
        super.onCreate()
        Purchases.logLevel = LogLevel.DEBUG
        Purchases.configure(PurchasesConfiguration.Builder(this, "goog_your_api_key").build())
    }
}
```

### Flutter

```dart
import 'package:purchases_flutter/purchases_flutter.dart';

Future<void> initRevenueCat() async {
  await Purchases.setLogLevel(LogLevel.debug);
  
  final config = PurchasesConfiguration(
    Platform.isIOS ? 'appl_xxx' : 'goog_xxx'
  );
  await Purchases.configure(config);
}
```

## User Identification

```swift
// Anonymous by default - RevenueCat generates ID
// Link to your user system:
Purchases.shared.logIn("your_user_id") { customerInfo, created, error in
    // created = true if new RevenueCat user was created
    // false if existing user was found
}

// On logout
Purchases.shared.logOut { customerInfo, error in }
```

## Fetch Offerings

Offerings = groups of products configured in RevenueCat dashboard.

```swift
Purchases.shared.getOfferings { offerings, error in
    guard let offerings = offerings else { return }
    
    // Current offering (the one you want to show)
    if let current = offerings.current {
        // Packages within the offering
        let monthly = current.monthly  // StandardPackage
        let annual = current.annual
        let lifetime = current.lifetime
        
        // Or get all packages
        let packages = current.availablePackages
    }
}
```

```dart
// Flutter
final offerings = await Purchases.getOfferings();
final current = offerings.current;
final packages = current?.availablePackages ?? [];

// Display
for (final package in packages) {
  print('${package.identifier}: ${package.storeProduct.priceString}');
}
```

## Purchase

```swift
Purchases.shared.purchase(package: package) { transaction, customerInfo, error, userCancelled in
    if let error = error {
        // Handle error
        return
    }
    if userCancelled {
        return
    }
    
    // Check entitlements
    if customerInfo?.entitlements["premium"]?.isActive == true {
        // Unlock premium
    }
}
```

```dart
// Flutter
try {
  final customerInfo = await Purchases.purchasePackage(package);
  if (customerInfo.entitlements.all['premium']?.isActive ?? false) {
    // Unlock premium
  }
} on PlatformException catch (e) {
  final errorCode = PurchasesErrorHelper.getErrorCode(e);
  if (errorCode != PurchasesErrorCode.purchaseCancelledError) {
    // Handle error
  }
}
```

## Check Entitlements

```swift
Purchases.shared.getCustomerInfo { customerInfo, error in
    if customerInfo?.entitlements["premium"]?.isActive == true {
        // User has premium
    }
}

// Or listen for changes
Purchases.shared.delegate = self

func purchases(_ purchases: Purchases, receivedUpdated customerInfo: CustomerInfo) {
    // Update UI based on customerInfo.entitlements
}
```

```dart
// Flutter - one-time check
final customerInfo = await Purchases.getCustomerInfo();
final isPremium = customerInfo.entitlements.all['premium']?.isActive ?? false;

// Listen for changes
Purchases.addCustomerInfoUpdateListener((customerInfo) {
  // Update state
});
```

## Restore Purchases

```swift
Purchases.shared.restorePurchases { customerInfo, error in
    // customerInfo contains restored entitlements
}
```

## Offerings Configuration (Dashboard)

1. **Products** → Create products matching App Store Connect / Play Console
2. **Entitlements** → Group products that unlock same features
3. **Offerings** → Create packages (monthly, annual, lifetime)
4. **Current Offering** → Which offering to show by default

Structure:
```
Offering: "default"
├── Package: "monthly" → Product: $4.99/month → Entitlement: "premium"
├── Package: "annual" → Product: $29.99/year → Entitlement: "premium"
└── Package: "lifetime" → Product: $79.99 → Entitlement: "premium"
```

## Webhooks

Configure in RevenueCat dashboard → Integrations → Webhooks.

```javascript
// Express endpoint
app.post('/revenuecat/webhook', (req, res) => {
  const event = req.body;
  
  switch (event.type) {
    case 'INITIAL_PURCHASE':
      grantAccess(event.app_user_id, event.product_id);
      break;
    case 'RENEWAL':
      extendAccess(event.app_user_id);
      break;
    case 'CANCELLATION':
      // User cancelled - will expire at period end
      markWillExpire(event.app_user_id);
      break;
    case 'EXPIRATION':
      revokeAccess(event.app_user_id);
      break;
    case 'BILLING_ISSUE':
      sendPaymentFailedEmail(event.app_user_id);
      break;
    case 'SUBSCRIBER_ALIAS':
      // User IDs merged
      break;
  }
  
  res.sendStatus(200);
});
```

Event types:
- INITIAL_PURCHASE
- RENEWAL
- CANCELLATION
- UNCANCELLATION
- EXPIRATION
- BILLING_ISSUE
- PRODUCT_CHANGE (upgrade/downgrade)
- TRANSFER (cross-platform)

## REST API

```bash
# Get subscriber info
curl -X GET \
  "https://api.revenuecat.com/v1/subscribers/$USER_ID" \
  -H "Authorization: Bearer $SECRET_API_KEY"

# Grant entitlement (promo)
curl -X POST \
  "https://api.revenuecat.com/v1/subscribers/$USER_ID/entitlements/$ENTITLEMENT_ID/promotional" \
  -H "Authorization: Bearer $SECRET_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"duration": "monthly"}'

# Revoke entitlement
curl -X POST \
  "https://api.revenuecat.com/v1/subscribers/$USER_ID/entitlements/$ENTITLEMENT_ID/revoke_promotionals" \
  -H "Authorization: Bearer $SECRET_API_KEY"
```

## Paywalls (RevenueCat Paywalls)

RevenueCat has native paywall templates:

```swift
import RevenueCatUI

// Present paywall
let paywallView = PaywallView()

// Or with options
PaywallView(
    offering: offerings.current,
    displayCloseButton: true
)

// Full-screen controller
let controller = PaywallViewController()
present(controller, animated: true)
```

```dart
// Flutter
import 'package:purchases_ui_flutter/purchases_ui_flutter.dart';

await RevenueCatUI.presentPaywall();

// Or with options
await RevenueCatUI.presentPaywallIfNeeded(
  requiredEntitlementIdentifier: 'premium',
);
```

## Debugging

```swift
// Enable debug logs
Purchases.logLevel = .debug

// Check configuration
Purchases.shared.getOfferings { offerings, error in
    print("Offerings: \(offerings?.all.keys ?? [])")
    print("Current: \(offerings?.current?.identifier ?? "none")")
}
```

Common issues:
- Products not loading → check API key, product IDs
- Entitlements not updating → check dashboard configuration
- Webhooks not firing → verify endpoint URL, check logs

## Testing

1. **Sandbox accounts** for iOS
2. **License testers** for Android (add in Play Console)
3. RevenueCat dashboard shows real-time events
4. Use `Purchases.logLevel = .debug` during development

### server.md

# Server-Side Receipt Verification

## Why Server Verification

Client-side validation is bypassable. Server verification:
- Prevents receipt forgery
- Enables refund handling
- Provides source of truth for entitlements
- Required for subscription management

## iOS: App Store Server API

### Verify Transaction

```javascript
// Node.js example
const jwt = require('jsonwebtoken');
const axios = require('axios');

async function verifyiOSTransaction(signedTransactionInfo) {
  // Decode JWS to get transactionId
  const decoded = jwt.decode(signedTransactionInfo, { complete: true });
  const transactionId = decoded.payload.transactionId;
  
  // Verify with App Store Server API
  const token = generateAppStoreJWT();
  
  const response = await axios.get(
    `https://api.storekit.itunes.apple.com/inApps/v1/transactions/${transactionId}`,
    { headers: { Authorization: `Bearer ${token}` } }
  );
  
  return response.data;
}

function generateAppStoreJWT() {
  const payload = {
    iss: 'YOUR_ISSUER_ID',
    iat: Math.floor(Date.now() / 1000),
    exp: Math.floor(Date.now() / 1000) + 3600,
    aud: 'appstoreconnect-v1',
    bid: 'com.your.app'
  };
  
  return jwt.sign(payload, PRIVATE_KEY, {
    algorithm: 'ES256',
    keyid: 'YOUR_KEY_ID'
  });
}
```

### Get Subscription Status

```javascript
async function getSubscriptionStatus(transactionId) {
  const token = generateAppStoreJWT();
  
  const response = await axios.get(
    `https://api.storekit.itunes.apple.com/inApps/v1/subscriptions/${transactionId}`,
    { headers: { Authorization: `Bearer ${token}` } }
  );
  
  // Returns subscription group status
  return response.data;
}
```

### Server Notifications V2

Configure in App Store Connect to receive:

```javascript
// Webhook endpoint
app.post('/apple/webhook', (req, res) => {
  const { signedPayload } = req.body;
  
  // Verify JWT signature
  const decoded = verifyAppleJWT(signedPayload);
  
  switch (decoded.notificationType) {
    case 'SUBSCRIBED':
      grantAccess(decoded.data.transactionInfo);
      break;
    case 'DID_RENEW':
      extendAccess(decoded.data.transactionInfo);
      break;
    case 'EXPIRED':
    case 'REFUND':
      revokeAccess(decoded.data.transactionInfo);
      break;
    case 'GRACE_PERIOD_EXPIRED':
      revokeAccess(decoded.data.transactionInfo);
      break;
  }
  
  res.sendStatus(200);
});
```

## Android: Google Play Developer API

### Setup

```javascript
const { google } = require('googleapis');

const auth = new google.auth.GoogleAuth({
  keyFile: 'service-account.json',
  scopes: ['https://www.googleapis.com/auth/androidpublisher']
});

const androidPublisher = google.androidpublisher({
  version: 'v3',
  auth
});
```

### Verify Purchase

```javascript
async function verifyAndroidPurchase(packageName, productId, purchaseToken) {
  const response = await androidPublisher.purchases.products.get({
    packageName,
    productId,
    token: purchaseToken
  });
  
  const purchase = response.data;
  
  // Check purchase state
  // 0 = purchased, 1 = canceled
  if (purchase.purchaseState !== 0) {
    throw new Error('Purchase not valid');
  }
  
  // Check consumption state for consumables
  // 0 = not consumed, 1 = consumed
  
  return {
    valid: true,
    orderId: purchase.orderId,
    purchaseTime: purchase.purchaseTimeMillis
  };
}
```

### Verify Subscription

```javascript
async function verifyAndroidSubscription(packageName, subscriptionId, purchaseToken) {
  const response = await androidPublisher.purchases.subscriptions.get({
    packageName,
    subscriptionId,
    token: purchaseToken
  });
  
  const sub = response.data;
  
  return {
    valid: true,
    expiryTime: parseInt(sub.expiryTimeMillis),
    autoRenewing: sub.autoRenewing,
    cancelReason: sub.cancelReason, // 0 = user, 1 = billing
    paymentState: sub.paymentState // 0 = pending, 1 = received, 2 = free trial, 3 = pending deferred
  };
}
```

### Real-Time Developer Notifications (RTDN)

Configure Pub/Sub in Google Cloud:

```javascript
const { PubSub } = require('@google-cloud/pubsub');

const pubsub = new PubSub();
const subscription = pubsub.subscription('play-rtdn');

subscription.on('message', async (message) => {
  const data = JSON.parse(Buffer.from(message.data, 'base64').toString());
  
  if (data.subscriptionNotification) {
    const { notificationType, purchaseToken, subscriptionId } = data.subscriptionNotification;
    
    switch (notificationType) {
      case 1: // RECOVERED
      case 2: // RENEWED
        await extendSubscription(purchaseToken);
        break;
      case 3: // CANCELED
      case 13: // EXPIRED
        await revokeSubscription(purchaseToken);
        break;
      case 5: // ON_HOLD (payment issue)
        await handlePaymentIssue(purchaseToken);
        break;
    }
  }
  
  message.ack();
});
```

## Database Schema

```sql
CREATE TABLE purchases (
  id UUID PRIMARY KEY,
  user_id UUID NOT NULL,
  platform ENUM('ios', 'android') NOT NULL,
  product_id VARCHAR(255) NOT NULL,
  transaction_id VARCHAR(255) UNIQUE NOT NULL,
  purchase_token TEXT, -- Android only
  original_transaction_id VARCHAR(255), -- iOS subscription family
  purchased_at TIMESTAMP NOT NULL,
  expires_at TIMESTAMP, -- For subscriptions
  is_active BOOLEAN DEFAULT true,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE entitlements (
  id UUID PRIMARY KEY,
  user_id UUID NOT NULL,
  entitlement_key VARCHAR(255) NOT NULL, -- e.g., 'premium', 'credits'
  source_purchase_id UUID REFERENCES purchases(id),
  granted_at TIMESTAMP DEFAULT NOW(),
  expires_at TIMESTAMP,
  is_active BOOLEAN DEFAULT true,
  UNIQUE(user_id, entitlement_key)
);
```

## Security Best Practices

1. **Always verify server-side** — never trust client
2. **Idempotent processing** — handle duplicate notifications
3. **Store raw receipts** — for dispute resolution
4. **Rate limit verification** — prevent abuse
5. **Use webhooks** — don't poll for status changes
6. **Log everything** — purchases are money, audit trail is essential

### storekit.md

# StoreKit 2 — iOS In-App Purchases

## Setup

```swift
import StoreKit

// Define product IDs
enum ProductID: String, CaseIterable {
    case premium = "com.app.premium"
    case credits100 = "com.app.credits.100"
}
```

## Fetching Products

```swift
func fetchProducts() async throws -> [Product] {
    let productIDs = ProductID.allCases.map { $0.rawValue }
    return try await Product.products(for: Set(productIDs))
}
```

## Purchase Flow

```swift
func purchase(_ product: Product) async throws -> Transaction? {
    let result = try await product.purchase()
    
    switch result {
    case .success(let verification):
        let transaction = try checkVerified(verification)
        await transaction.finish()
        return transaction
        
    case .pending:
        // Ask-to-Buy or requires action
        return nil
        
    case .userCancelled:
        return nil
        
    @unknown default:
        return nil
    }
}

func checkVerified<T>(_ result: VerificationResult<T>) throws -> T {
    switch result {
    case .verified(let safe):
        return safe
    case .unverified(_, let error):
        throw error
    }
}
```

## Transaction Observer

```swift
// Start on app launch
func observeTransactionUpdates() -> Task<Void, Never> {
    Task.detached {
        for await result in Transaction.updates {
            guard let transaction = try? result.payloadValue else { continue }
            // Grant entitlement
            await self.updateEntitlements(transaction)
            await transaction.finish()
        }
    }
}
```

## Current Entitlements

```swift
func checkEntitlements() async -> Set<String> {
    var entitlements: Set<String> = []
    
    for await result in Transaction.currentEntitlements {
        guard let transaction = try? result.payloadValue else { continue }
        
        if transaction.revocationDate == nil {
            entitlements.insert(transaction.productID)
        }
    }
    return entitlements
}
```

## Subscriptions

```swift
func checkSubscriptionStatus(_ productID: String) async -> Product.SubscriptionInfo.Status? {
    guard let product = try? await Product.products(for: [productID]).first,
          let subscription = product.subscription else { return nil }
    
    let statuses = try? await subscription.status
    return statuses?.first { $0.state == .subscribed || $0.state == .inGracePeriod }
}

// Subscription states
switch status.state {
case .subscribed:
    // Active subscription
case .inGracePeriod:
    // Payment failed, still has access (prompt to update payment)
case .inBillingRetryPeriod:
    // Payment failing, Apple retrying
case .expired:
    // No longer active
case .revoked:
    // Refunded or family sharing revoked
}
```

## App Store Server API (Server-Side)

Verify transactions server-side using JWS:

```swift
// Transaction contains signedPayload (JWS)
// Send to your server for verification

// Server verifies:
// 1. JWS signature with Apple's public key
// 2. Bundle ID matches
// 3. Transaction hasn't been revoked
```

## Testing

Use StoreKit Testing in Xcode:
1. Create StoreKit Configuration File
2. Define products matching App Store Connect
3. Run in simulator or device
4. Use Xcode's Transaction Manager to simulate states

Sandbox testing:
- Create sandbox tester in App Store Connect
- Sign out of App Store on device
- Purchase triggers sandbox login
- Subscriptions renew quickly (monthly = 5 min)

## Common Issues

| Issue | Cause | Fix |
|-------|-------|-----|
| Products empty | Wrong product IDs | Match App Store Connect exactly |
| Purchase stuck | Transaction not finished | Always call `transaction.finish()` |
| Family sharing not working | Not checking ownershipType | Check `transaction.ownershipType` |
| Renewals not detected | No observer running | Start observer on app launch |

### testing.md

# Testing In-App Purchases — Sandbox & Debug

## Test Environments

| Platform | Dev/Debug | Sandbox | Production |
|----------|-----------|---------|------------|
| iOS | StoreKit Config file | Sandbox accounts | Real accounts |
| Android | License testers | Internal testing | Production |
| RevenueCat | Sandbox mode | Sandbox accounts | Production API key |

## iOS Testing

### StoreKit Configuration File (Xcode)

Best for local development - no App Store Connect needed.

1. File → New → File → StoreKit Configuration File
2. Add products matching your planned App Store Connect products
3. Run in simulator or device

```swift
// Products work immediately in Xcode
let products = try await Product.products(for: ["com.app.premium"])
```

Xcode Transaction Manager:
- Approve/decline transactions
- Refund purchases
- Expire subscriptions
- Test interruptions

### Sandbox Accounts

For testing against real App Store infrastructure:

1. App Store Connect → Users and Access → Sandbox Testers
2. Create test account (use fake email you control)
3. On device: Settings → App Store → Sign out
4. In app, purchase triggers sandbox login

Sandbox subscription durations:
| Real | Sandbox |
|------|---------|
| 3 days | 2 min |
| 1 week | 3 min |
| 1 month | 5 min |
| 2 months | 10 min |
| 3 months | 15 min |
| 6 months | 30 min |
| 1 year | 1 hour |

Renewals: Max 6 renewals per subscription, then expires.

### StoreKit Testing in CI

```swift
// Enable testing mode
@available(iOS 15.0, *)
struct StoreKitTestPlan {
    static func runTests() async throws {
        let session = try SKTestSession(configurationFileNamed: "Products")
        session.disableDialogs = true
        session.clearTransactions()
        
        // Test purchase flow
        let products = try await Product.products(for: ["premium"])
        let result = try await products[0].purchase()
        
        // Verify
        guard case .success(let verification) = result,
              case .verified(let transaction) = verification else {
            throw TestError.purchaseFailed
        }
        
        await transaction.finish()
    }
}
```

## Android Testing

### License Testers

1. Play Console → Settings → License testing
2. Add Gmail accounts
3. Those accounts get free purchases in alpha/beta

### Internal Testing Track

1. Play Console → Testing → Internal testing
2. Upload APK/AAB
3. Add testers by email
4. Testers install via Play Store link

### Test Cards

Google provides test card numbers:
- 4111 1111 1111 1111 - Always succeeds
- 4000 0000 0000 0002 - Always declines

### Billing Response Codes

```kotlin
// Force specific responses in test mode
billingClient.queryProductDetailsAsync(params) { result, details ->
    when (result.responseCode) {
        BillingClient.BillingResponseCode.OK -> // Success
        BillingClient.BillingResponseCode.USER_CANCELED -> // User backed out
        BillingClient.BillingResponseCode.SERVICE_UNAVAILABLE -> // Retry
        BillingClient.BillingResponseCode.ITEM_ALREADY_OWNED -> // Already purchased
        BillingClient.BillingResponseCode.ITEM_NOT_OWNED -> // Not owned (for consume)
    }
}
```

## RevenueCat Testing

### Debug Mode

```swift
// Enable verbose logging
Purchases.logLevel = .debug

// Use sandbox environment
Purchases.configure(
    with: Configuration.Builder(withAPIKey: "appl_xxx")
        .with(usesStoreKit2IfAvailable: true)
        .build()
)
```

### Sandbox Detection

```swift
Purchases.shared.getCustomerInfo { info, error in
    if info?.entitlements.verification == .notRequested {
        print("Running in sandbox")
    }
}
```

### Dashboard Sandbox View

RevenueCat dashboard → Toggle "View sandbox data" to see test transactions.

## Common Test Scenarios

### 1. First Purchase
```
1. Fresh install
2. View paywall
3. Select product
4. Complete purchase
5. Verify entitlement granted
6. Verify receipt sent to server
```

### 2. Restore Purchase
```
1. Fresh install on new device
2. Same account signed in
3. Tap restore
4. Verify entitlements restored
5. No duplicate charges
```

### 3. Subscription Renewal
```
1. Purchase subscription (sandbox: 5 min = 1 month)
2. Wait for renewal
3. Verify access extended
4. Verify webhook received (RENEWAL event)
```

### 4. Subscription Cancellation
```
1. Active subscription
2. Cancel via device settings
3. Access continues until period end
4. After period: access revoked
5. Webhook received (EXPIRATION)
```

### 5. Payment Failure (Involuntary Churn)
```
1. Active subscription
2. Simulate payment failure
3. Grace period begins
4. Retry period
5. Eventually expires if not fixed
```

### 6. Upgrade/Downgrade
```
1. Monthly subscription active
2. Upgrade to annual
3. Verify proration correct
4. Old subscription cancelled
5. New subscription active
```

### 7. Refund
```
1. Active purchase
2. Request refund (via Apple/Google)
3. Webhook received (REFUND)
4. Access revoked immediately
```

### 8. Family Sharing (iOS)
```
1. User A purchases
2. User B on family plan
3. User B gets access via family sharing
4. Verify ownershipType is familyShared
```

## Test Checklist

### Before Launch

**Purchases:**
- [ ] Products load correctly
- [ ] Prices display in local currency
- [ ] Purchase flow completes
- [ ] Entitlements granted after purchase
- [ ] Transaction finished (not pending)

**Restoration:**
- [ ] Restore button works
- [ ] Cross-device restore works
- [ ] No duplicate entitlements
- [ ] Family sharing handled

**Subscriptions:**
- [ ] Renewal works
- [ ] Cancellation handled
- [ ] Grace period works
- [ ] Upgrade/downgrade prorates
- [ ] Expiration revokes access

**Edge Cases:**
- [ ] Network offline during purchase
- [ ] App killed during purchase
- [ ] Pending transactions on launch
- [ ] Already owned item
- [ ] Invalid product IDs

**Server:**
- [ ] Webhooks received
- [ ] Receipts validated
- [ ] Entitlements stored
- [ ] Refunds handled

## Debugging Tools

### iOS

```swift
// Print all transactions
for await result in Transaction.all {
    print(result)
}

// Check current entitlements
for await result in Transaction.currentEntitlements {
    if let transaction = try? result.payloadValue {
        print("\(transaction.productID): \(transaction.purchaseDate)")
    }
}
```

### Android

```kotlin
// Log purchase state
billingClient.queryPurchasesAsync(QueryPurchasesParams.newBuilder()
    .setProductType(BillingClient.ProductType.SUBS)
    .build()
) { result, purchases ->
    purchases.forEach { 
        Log.d("IAP", "Purchase: ${it.products} - ${it.purchaseState}")
    }
}
```

### RevenueCat

```swift
// Debug customer info
Purchases.shared.getCustomerInfo { info, error in
    print("Original app user ID: \(info?.originalAppUserId ?? "nil")")
    print("Active subscriptions: \(info?.activeSubscriptions ?? [])")
    print("Entitlements: \(info?.entitlements.active.keys ?? [])")
}
```

## Automated Testing

### Unit Tests (Mocked)

```swift
protocol PurchaseService {
    func purchase(_ productId: String) async throws -> Bool
}

class MockPurchaseService: PurchaseService {
    var shouldSucceed = true
    
    func purchase(_ productId: String) async throws -> Bool {
        if shouldSucceed {
            return true
        } else {
            throw PurchaseError.failed
        }
    }
}

// Test
func testPurchaseSuccess() async throws {
    let mock = MockPurchaseService()
    mock.shouldSucceed = true
    let result = try await mock.purchase("premium")
    XCTAssertTrue(result)
}
```

### Integration Tests (StoreKit Config)

```swift
@available(iOS 15.0, *)
class StoreKitIntegrationTests: XCTestCase {
    var session: SKTestSession!
    
    override func setUp() async throws {
        session = try SKTestSession(configurationFileNamed: "Products")
        session.disableDialogs = true
        session.clearTransactions()
    }
    
    func testPurchaseFlow() async throws {
        // Real StoreKit 2 calls against local config
        let products = try await Product.products(for: ["premium"])
        XCTAssertFalse(products.isEmpty)
        
        let result = try await products[0].purchase()
        
        guard case .success(let verification) = result else {
            XCTFail("Purchase failed")
            return
        }
        
        let transaction = try XCTUnwrap(verification.payloadValue)
        XCTAssertEqual(transaction.productID, "premium")
        
        await transaction.finish()
    }
}
```


## [Inlined Source Files]

### _meta.json

```json
{
  "owner": "ivangdavila",
  "slug": "in-app-purchases",
  "displayName": "In-App Purchases",
  "latest": {
    "version": "1.0.0",
    "publishedAt": 1771367094112,
    "commit": "https://github.com/openclaw/skills/commit/ff69b589e3900eecfb30bd5fc92775ac2e8ef00a"
  },
  "history": []
}
```

