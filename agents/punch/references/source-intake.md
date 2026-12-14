# Source intake: methods

## X / Twitter posts (no login)
1. Take the numeric ID from the URL (`/status/<ID>`).
2. Text, media and link card: `https://cdn.syndication.twimg.com/tweet-result?id=<ID>&token=a`. Read `text`, `mediaDetails[].media_url_https` and `card.binding_values` (title, description, card_url).
3. Fallback: `https://publish.twitter.com/oembed?url=<post URL>`.
4. Resolve t.co links with a HEAD request. Images: add `?name=large`.

## Paywalls
Search the headline plus the key entities; prefer outlets that name the original (e.g. "citing The Information"). Check the alternative page for the exact figures before citing it.

## Site loop
Open the site's index or latest list, pick ≤3 headlines on our lenses, and read only for the key points.

## Logging
Add the source to Scout's repository (name, URL, type, what it is good for, paywall status), card it with an ID, and record it in the hotel's sources log.
