# Gmail commerce-provider triage: purchases/logistics vs marketing

Use this when a user wants to reduce Gmail noise from retailers/marketplaces while preserving purchase, delivery, billing, and account-history messages.

## Core rule

Never treat all retailer mail as marketing. Providers often use marketing-looking subjects for real order events, and marketing teams reuse purchase/logistics words (`delivery`, `order`, `payment`, `package`) in promotional copy.

Default workflow:

1. Count and sample first: `date`, `from`, `subject` only.
2. Apply labels only; do not archive/delete/mark-read until the user reviews.
3. Split into at least three labels:
   - `Cleanup/Purchases/<Provider>` — receipts, invoices, order placement/payment/refund/account/billing.
   - `Cleanup/Logistics/<Provider>` — package, customs, tracking, shipped, delivered, in-country, pickup.
   - `Cleanup/Marketing/<Provider>` — sale, deals, recommended items, cart nudges, re-engagement.
4. Prefer sender-domain signals over subject words when available.
5. After labelling, sample each bucket and run a second pass to move obvious false positives.

## AliExpress lessons

The phrase `Cleared customs` / `Package <number> has cleared customs` is a keep/logistics signal, not marketing.

Stronger AliExpress keep/logistics signals:

```text
from:transaction@notice.aliexpress.com
subject:("Package" OR "cleared customs" OR "clearing customs" OR "in your country/region" OR "out for delivery" OR delivered OR tracking)
```

Useful logistics label query:

```text
from:(aliexpress.com OR mail.aliexpress.com) (
  from:transaction@notice.aliexpress.com OR
  subject:("cleared customs" OR customs OR package OR parcel OR tracking OR "track your" OR delivery OR delivered OR "out for delivery" OR shipped OR "on its way" OR "in your country/region" OR "awaiting confirmation")
)
-subject:("special delivery" OR "ordered this" OR "payment trick" OR "to pair with" OR "new obsession" OR "sit down" OR savings OR sale OR picks OR deals)
```

Common AliExpress marketing signals:

```text
from:(selections.aliexpress.com OR deals.aliexpress.com OR newarrival.aliexpress.com OR promotion@aliexpress.com)
subject:(sale OR deals OR picks OR coupon OR discount OR wishlist OR cart OR "price drop" OR "shop now" OR "new obsession" OR "you might want to sit down" OR "ordered this" OR "special delivery" OR "payment trick" OR "extra savings")
```

Pitfall: phrases like `0 ordered this home item`, `30 ordered this home item`, `Free Delivery on First Buy`, `No Delivery Charge`, `Swiftly secure your order now`, and `A special delivery` are promotional even though they contain order/delivery words.

## Kogan / Adobe / Apple patterns

Kogan:
- Purchase/account-ish: `subject:(order OR receipt OR invoice OR shipped OR dispatched OR delivered OR purchase OR payment OR billing OR "one time link" OR "tax invoice")`
- Marketing-ish: store-news/newsletter senders and messages not matching purchase/account terms.
- Sample before action; Kogan may be much smaller in one Gmail account than the user expects.

Adobe:
- Treat billing/subscription/verification/payment/declined/suspended messages as account/purchase-ish, not marketing.
- Do not bulk archive/delete Adobe without sampling; it can include active subscription/billing problems.

Apple:
- Usually lower volume; leave alone unless the user explicitly asks. Apple Support emails often include appointments, coverage, repairs, receipts.

## Facebook / social-provider split

For Facebook, split security from re-engagement:

```text
# Keep/security bucket
from:security@facebookmail.com

# Re-engagement/noise bucket
from:(friendupdates@facebookmail.com OR notification@facebookmail.com OR update@facebookmail.com) -from:security@facebookmail.com
```

Do not assume all social-provider mail is safe to delete; old tag/photo/event notifications may be historically useful to the user. Label first.

## Unsubscribe links

- Extract `List-Unsubscribe` / `List-Unsubscribe-Post` headers as metadata candidates, but do not click them automatically.
- Do not dump one-click unsubscribe URLs into chat by default; they often contain account-specific tokens. Tell the user to use Gmail's own Unsubscribe UI, or provide a specific provider's tokenized link only if they explicitly request it.
- If displaying unsubscribe URLs, redact obvious `token=`, `code=`, or similar parameters.

## Review queries after labelling

```text
label:"Cleanup/Marketing/AliExpress"
label:"Cleanup/Logistics/AliExpress"
label:"Cleanup/Purchases/AliExpress"
label:"Cleanup/Marketing/Kogan"
label:"Cleanup/Purchases/Kogan"
label:"Cleanup/Purchases/Adobe"
label:"Cleanup/Marketing/Adobe"
label:"Cleanup/Social/Facebook_Reengagement"
label:"Cleanup/Social/Facebook_Security_Keep"
```

Only after the user reviews should you propose reversible archive actions for approved marketing labels.
