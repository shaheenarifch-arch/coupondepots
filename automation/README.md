# CouponDepots: how new codes get on the site

Once a month (the 2nd, 5:38 AM Eastern) a Claude scheduled task collects the month's codes from every affiliate network (Awin, Rakuten, CJ, DCMnetwork, Impact, Travelpayouts and stores that write directly), adds the codes to [`promos.json`](../promos.json) and pushes to `main`. The [deploy](https://github.com/shaheenarifch-arch/coupondepots/actions) then builds [coupondepots.info](https://coupondepots.info/). It runs inside the Claude plan, so there is no separate API bill.

`promo-pipeline.gs` is the older Apps Script version. It was never switched on and needs a paid API key. Leave it off while the scheduled task runs.

## Where the codes come from

- **Gmail:** Awin promo emails, plus any affiliate email from another network or a store's own affiliate manager.
- **Network dashboards:** Rakuten and CJ keep most codes in their own sites, so the task reads those in Chrome. It needs the computer on, Chrome open and the accounts signed in: [Rakuten](https://publisher.rakutenadvertising.com), [CJ](https://members.cj.com). If one is signed out, that network is skipped and reported.

Stores outside Awin need their own tracking link in the brand's `link` field, and `network` set (`Rakuten`, `CJ`, `DCMnetwork`). `mid` is that network's advertiser ID.

## Rules

- Only programs we have joined: the email says "which you are participating in".
- Only what the email states. No guessed amounts, end dates or codes. If the amount isn't stated, leave the code out.
- Never list adult, cannabis, vaping, weapons or gambling programs, or the closed programs in `CLOSED_MIDS` (`build.py`).
- New stores need a real product photo from their own website.
- Codes with no end date stay up for 30 days from `listed`. Everything disappears in the shopper's browser the day after `expires`.

## Format of an offer in `promos.json`

```json
{"mid": 40882, "code": "BSD39", "value": "$39", "unit": "OFF", "title": "$39 off orders of $159 or more",
 "detail": "One use per customer.", "listed": "2027-01-01", "expires": "2027-01-31", "calc": {"amt": 39, "min": 159}}
```

| Field | Meaning |
|---|---|
| `mid` | Awin merchant ID. The store must be in `brands` here or in `stores.json` (inside `source.zip`) |
| `code` | Leave out for a sale that needs no code |
| `starts` / `expires` | Dates the email gives. If it ends early in the morning US time, use the day before |
| `upto` | `true` when the value is a maximum ("up to 50% off") |
| `only` | Set when the code works on certain items only, worded to follow "If it's ..." (example: `"a V-part wig"`) |
| `url` | A page on the store to open instead of its home page (Awin stores) |
| `calc` | The rule the "What's in your cart?" calculator uses. Leave it out if the saving can't be worked out from a cart total |

`calc` can be `{"pct": 15, "min": 50}`, `{"amt": 29, "min": 129}`, `{"tiers": [[99, 10], [149, 20]]}` (spend, dollars off) or `{"ptiers": [[50, 15], [100, 18]]}` (spend, percent off). Add `"over": true` when the order must be **more than** the amount ("over $99"), and `"auto": true` when the store takes it off without a code.

Check the file before pushing: `python3 scripts/check_promos.py`

## Company registration prices

The "Starting a company?" table is `START` in `build.py` (inside `source.zip`). Update the prices and `START_CHECKED` together, only after reading both companies' price pages.
