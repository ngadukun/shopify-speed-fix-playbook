#!/usr/bin/env python3
"""The $250 Shopify Speed Fix — a 72-hour zero-capital $500 playbook.

Writes the playbook to entry.txt inside MAKEFUN_OUTPUT_DIR
(script-dir fallback). Stdlib only.
"""

import os

PLAYBOOK = """THE $250 SHOPIFY SPEED FIX
A 72-Hour Zero-Capital $500 Playbook for One Solo Developer
============================================================

THE PROMISE
-----------
$0 upfront capital. One AI coding assistant. 72 hours. $500 in your
pocket, paid on completion. No blog, no audience, no learning to code,
no job applications. You sell one concrete fix to stores that are
already losing money every hour it stays unfixed.

THE MATH (do this first, it is the whole plan)
----------------------------------------------
Price per fix:            $250
Sales needed:             2
Total:                    2 x $250 = $500
Payment terms:            50% upfront ($125) via a free Stripe payment
                          link, 50% ($125) on delivery of the
                          before/after report.
Cost of every tool used:  $0 (free tiers only, listed below).

THE BUYER AND THEIR PAIN
------------------------
Buyer: a small Shopify store owner (1-5 staff, usually the founder
doing everything) whose mobile store scores UNDER 50 on Google
PageSpeed Insights and is bleeding checkout conversions.
Pain: every second of mobile load time costs roughly 7% of
conversions. Their store loads in 6-9 seconds on a phone. Shoppers
bounce before the buy button even renders. They can feel it in
sales but they do not know how to fix it, and a Shopify agency
quotes $1,500+ and a two-week wait. The owner is usually the
founder doing everything — support, packing, ads — so a one-day
fix from one person is exactly what they will buy.
Why they say yes: $250 is one day of lost sales for them. You fix
it in one day, for one-sixth of the agency price.

THE DELIVERABLE (exactly what $250 buys)
----------------------------------------
A one-day speed fix, delivered within 24 hours of payment:
  1. Compress every above-the-fold image (hero, product hero shots)
     to WebP at quality 80, max width 1200px, lazy-load everything
     below the fold.
  2. Remove 3 or more unused apps (old pop-up apps, dead review
     widgets, abandoned chat widgets) from the theme.
  3. Defer every non-critical script (chat widgets, tracking pixels,
     social feeds) so it loads after the page renders.
  4. Clean the theme: remove unused CSS/JS from the theme files,
     minify what remains.
  5. A before/after PageSpeed Insights report (mobile score before,
     mobile score after, load time before/after) as a one-page PDF.
Target result: mobile score from under 50 to 70+, load time cut
by at least 40%. If the score does not improve by at least 20
points, the second $125 is waived — that guarantee is what closes
the sale.

THE TOOLS (all free tier, $0)
-----------------------------
- Google PageSpeed Insights (pagespeed.web.dev) — free speed test.
- Google search — find stores.
- BuiltWith free lookup (builtwith.com) — confirm a store runs
  Shopify.
- TinyPNG free tier (tinypng.com) — compress images, 500 free
  images a month.
- Stripe payment links — free to create, no monthly fee; Stripe
  takes its normal card fee only when you get paid.
- Your AI coding assistant — writes the theme edits, the
  image-compression script, and the before/after report.
- Gmail (free) — send the outreach emails.
- Google Sheets (free) — track the 20 stores, scores, and replies.

FIND THE BUYERS (free, exact steps)
-----------------------------------
Step 1. Google this exact search, one niche at a time:
    site:myshopify.com "handmade candles"
    site:myshopify.com "pet treats"
    site:myshopify.com "skincare"
    site:myshopify.com "coffee beans"
    site:myshopify.com "baby clothes"
    Pick niches where a $250 fix is pocket change next to one day
    of sales, and where the owner is reachable by email.
Step 2. Open each store. If it looks alive (products in stock,
    Instagram linked, recent posts), run the free BuiltWith lookup
    to confirm it is Shopify.
Step 3. Run the store's homepage through PageSpeed Insights,
    mobile tab. Write down the exact mobile score and the single
    slowest element PageSpeed names (usually "largest contentful
    paint image" or one named script).
Step 4. Keep only stores scoring UNDER 50. Find the owner's email
    on the contact page, footer, or Instagram bio. Log store URL,
    score, slowest element, and email in the sheet.
Step 5. Stop at 20 qualified stores. Do not prospect more before
    you have sent the first 20 messages — prospecting is not
    earning.

THE OUTREACH SCRIPT (copy, fill the brackets, send as-is)
---------------------------------------------------------
Subject: Your [Store Name] mobile store scores [X]/100 — I can fix
it in a day for $250

Hi [Owner's first name],

I ran your store [store URL] through Google PageSpeed Insights
today. Your mobile score is [X]/100, and the slowest part is
[exact slowest element, e.g. "your 4.2 MB hero image on the
homepage"]. That is costing you checkouts — shoppers on phones
leave before your buy button loads.

I fix exactly this for small Shopify stores. In 24 hours I will:
compress your above-the-fold images, remove your unused apps,
defer the non-critical scripts, and send you a before/after
PageSpeed report. Target: mobile score 70+, load time cut by 40%.
If the score does not rise by at least 20 points, you do not pay
the second half.

Price is $250 — $125 to start, $125 on delivery. I have one slot
open today. Want me to start with a free 5-minute audit of your
homepage so you can see the exact fixes first?

[Your first name]
[Your email]

Send it by email. If there is no email, send the same text as an
Instagram DM, minus the subject line. Send 20 in the first 8
hours. Expect roughly 4-6 replies and 1-2 sales from 20 sends —
that is a 5-10% close rate, which is exactly why the plan starts
with 20 stores and not 5.

IF A PROSPECT SAYS NO
---------------------
Do not argue. Reply with this exact message:
    "No problem — want the free 5-minute audit anyway? I'll send
    you the three biggest speed drains on your homepage, no
    charge, and you can fix them yourself or hire anyone you
    like."
About half say yes to the free audit. The audit email names the
three fixes and ends with: "I can do all three today for $250,
$125 to start." Roughly one in three audit-takers converts.
A "no" is a "not yet" — log it, move to the next store, and
re-message the audit-takers on day 3 if the slot is still open.

HOW THE AI CODING ASSISTANT DOES THE WORK
------------------------------------------
You never touch theme code by hand. For each paying store:
  1. Ask the assistant: "Write a Python script that compresses
     every image in this folder to WebP quality 80, max width
     1200px, and reports before/after file sizes." Run it on the
     store's theme images (the owner gives you collaborator
     access — a free Shopify staff account, no password shared).
  2. Ask the assistant: "List the unused apps in this theme.liquid
     and tell me exactly which script tags to remove and which to
     defer." Paste in the theme file.
  3. Ask the assistant: "Rewrite this theme file with the unused
     CSS removed and the remaining JS deferred, keeping the layout
     identical."
  4. Ask the assistant: "Turn these two PageSpeed screenshots and
     scores into a one-page before/after report PDF."
  5. You verify: load the store on your phone, click through
     checkout, confirm nothing broke, then send the report and
     the invoice for the second $125.
Each fix takes 2-3 hours of your time, most of it waiting on the
assistant and the owner's replies.

THE 72-HOUR TIMELINE (hour by hour)
------------------------------------
HOURS 0-8 — PROSPECT (Day 1 morning)
  0:00-1:00  Set up: Stripe payment link, tracking sheet, email
             template saved as a draft.
  1:00-4:00  Google-search 5 niches, BuiltWith-check, PageSpeed-test
             20 stores scoring under 50, log emails.
  4:00-8:00  Send all 20 outreach messages. Do not stop at 10.
             Replies start arriving within the hour.

HOURS 8-32 — CLOSE AND DELIVER FIX #1 (Day 1 afternoon - Day 2)
  8:00-12:00 Answer replies. Send the free 5-minute audit to
             anyone hesitant. Close sale #1: send the Stripe link,
             collect $125 upfront.
 12:00-16:00 Get collaborator access, run the AI-assisted fix.
 16:00-24:00 Verify on your phone, send the before/after report,
             collect the second $125. Running total: $250.
 24:00-32:00 Sleep, then reply to overnight messages and send
             audits to anyone who asked.

HOURS 32-56 — SECOND BATCH, SALE #2 (Day 2 - Day 3)
 32:00-40:00 Prospect a fresh batch of 20 stores the same way.
             Send 20 more messages.
 40:00-48:00 Close sale #2 ($125 upfront), deliver fix #2 with the
             assistant, verify, send report, collect $125.
             Running total: $500. The target is hit.
 48:00-56:00 Buffer: finish any late fix, answer stragglers.

HOURS 56-72 — CLOSE OUT (Day 3)
 56:00-64:00 Ask both buyers for a one-line testimonial and
             permission to screenshot their before/after scores.
 64:00-72:00 Final delivery: both reports sent, both invoices
             paid, testimonials saved. $500 banked. You now have
             proof, testimonials, and a repeatable process — the
             next $500 is the same 72 hours, starting from warm
             referrals instead of cold search.

FALLBACK BUYER (if Shopify replies run dry)
-------------------------------------------
WooCommerce stores have the exact same problem and are found the
exact same way: Google "site:*.com" plus a niche, confirm
WooCommerce with the free BuiltWith lookup, test with PageSpeed
Insights, keep scores under 50. The fix is identical — compress
images, remove unused plugins, defer scripts — and the price,
script, and timeline do not change. Swap "Shopify" for
"WooCommerce" in the email and send the same 20 messages.
Use this fallback only after the first 20 Shopify messages are
sent and answered, never instead of them.

WHAT NOT TO DO
--------------
- Do not start a blog, grow an audience, or "learn to code"
  first. None of that pays in 72 hours.
- Do not apply to jobs or freelance marketplaces and wait for a
  reply. You are selling direct to a named store with a named
  problem.
- Do not lower the price below $250. A $50 fix attracts owners
  who haggle and ghost; $250 attracts owners who want it done.
- Do not prospect more stores before sending the first 20
  messages. Prospecting feels like work and pays $0.
- Do not skip the guarantee. "No 20-point improvement, no
  second payment" is the sentence that turns a maybe into a yes.

CHECKLIST (tick each one off)
-----------------------------
[ ] Stripe payment link created ($250, two-payment wording saved)
[ ] 20 Shopify stores scored under 50, logged in the sheet
[ ] 20 outreach messages sent (hours 0-8)
[ ] Sale #1 closed: $125 upfront received
[ ] Fix #1 delivered + report sent: $125 received (total $250)
[ ] Second batch of 20 stores prospected and messaged
[ ] Sale #2 closed: $125 upfront received
[ ] Fix #2 delivered + report sent: $125 received (total $500)
[ ] 2 testimonials collected
[ ] $500 in the bank by hour 72
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PLAYBOOK)


if __name__ == "__main__":
    main()
