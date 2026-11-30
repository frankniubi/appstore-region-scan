# Subscription product identifiers

StoreKit/Play Billing product identifiers recovered from the official app binaries.
They are stable per app; the storefront decides the currency and price.

## Claude (`com.anthropic.claude`)

| Product ID | Plan |
| --- | --- |
| `claude-pro-monthly` | Claude Pro, monthly |
| `claude-pro-annual` | Claude Pro, annual |
| `com.anthropic.claude.max` | Claude Max, monthly |
| `com.anthropic.claude.ultra` | Claude Ultra, monthly |

Claude serves its catalog from `GET /api/organizations/{org}/subscriptions/iap/android`
and `GET /api/organizations/{org}/prepaid/iap/android`.

## ChatGPT (`com.openai.chat`)

| Product ID | Plan |
| --- | --- |
| `oai-chatgpt-plus-1m-1999` | ChatGPT Plus, monthly |
| `oai-chatgpt-go-1m-1000` | ChatGPT Go, monthly |

`ChatGPT Plus` is listed twice on the App Store at two very different prices (about
$20 and about $200); only the $20 tier maps to a product id visible in the binary.

## Where the prices come from

Neither app exposes its product list on a rewritable web endpoint, so the price you pay
is decided by the App Store storefront tied to the Apple ID. Cross-region differences for
the same product id are the lever, not the id itself.

## Recovering these again

1. Fetch the APK bundle from APKMirror (`chatgpt-*-android-apk-download/download/?key=...`).
2. Unzip, then scan `base.apk`'s `classes*.dex` for `oai-chatgpt*` and `claude-pro*` /
   `com.anthropic.claude.max|ultra`.

The identifiers are compiled into the client, so they change only with a new app release.
