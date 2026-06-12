# Gmail safe cleanup and noisy-notification triage

Use this when the user wants to reduce Gmail noise while keeping historically important mail safe.

## Principles

- Default to reversible actions: label first, then archive; do not permanently delete.
- Start with top-level counts and sample subjects/from/date, not a deep body-content dive.
- Preserve historically important buckets: `has:attachment older:2020/01/01`, `is:starred`, `is:important`, account/security emails, legal/financial/lease/medical/travel documents.
- For sensitive searches, report metadata and candidate locations only. Do not echo recovery phrases, passwords, seed words, tokens, or message bodies containing secrets.
- If the user asks for cleanup, show proposed queries and counts before modifying mail.

## Read-only triage buckets

Run Gmail metadata/count searches first. Useful starting queries:

```text
from:(facebookmail.com)
from:(facebookmail.com) -from:security@facebookmail.com
from:(digest-noreply@quora.com OR noreply@quora.com)
from:digest-noreply@quora.com
from:(notify@protonmail.ch OR notify@proton.me) subject:("new message" OR "new message(s)")
from:newsletter@instructables.com
from:newsletter@email.newscientist.com
from:no-reply@accounts.google.com
from:message@adobe.com
from:AppleSupport@email.apple.com
category:social
category:promotions
category:forums
is:unread older:2024/01/01
has:attachment older:2020/01/01
is:starred
is:important
```

For each bucket, collect:

- count
- exact Gmail query
- 3-5 sample messages: date, from, subject only
- a recommendation: keep, label-only, label+archive, or review manually

## Safe action pattern

1. Create labels named under a cleanup namespace, e.g.:
   - `Cleanup/Facebook`
   - `Cleanup/QuoraDigest`
   - `Cleanup/ProtonNotifications`
   - `Cleanup/OldUnread`
   - `Cleanup/Newsletters`
   - `Cleanup/Purchases/<Provider>`
   - `Cleanup/Logistics/<Provider>`
   - `Cleanup/Marketing/<Provider>`
2. Apply labels to matching messages.
3. Sample each label after applying it; run a correction pass if the sample shows false positives.
4. Archive only buckets the user approved.
5. For old unread, label before marking read:
   - label: `Cleanup/OldUnreadBefore2024`
   - then remove `UNREAD`
6. Do not trash/delete unless the user explicitly requests it after seeing counts and examples.

For commerce providers, also load `references/gmail-commerce-provider-triage.md`. Do not classify all retailer mail as marketing; preserve purchases, logistics/tracking, billing, and account/security mail separately.

## Good easy wins

Usually safe to label+archive after confirmation:

```text
from:(facebookmail.com) -from:security@facebookmail.com
from:digest-noreply@quora.com
from:newsletter@instructables.com
from:newsletter@email.newscientist.com
from:(notify@protonmail.ch OR notify@proton.me) subject:("new message" OR "new message(s)")
```

Use caution or review manually:

```text
from:no-reply@accounts.google.com
has:attachment older:2020/01/01
is:starred
is:important
from:AppleSupport@email.apple.com
from:message@adobe.com
from:(aliexpress.com OR mail.aliexpress.com)
from:(kogan.com)
```

Retailer/marketplace caution: terms like `order`, `delivery`, `payment`, and `package` can appear in both purchase/logistics mail and promotional copy. Use separate purchases/logistics/marketing labels and sample each bucket before archiving.

## Reporting template

```text
No mail was modified.

Top easy wins:
1. <bucket>: <count>
   Query: <query>
   Sample: <brief samples>
   Recommendation: label + archive / keep / review

Safest next batch:
- <query 1>
- <query 2>

If approved, I will create labels first and archive only the approved labelled buckets. Nothing will be permanently deleted.
```
