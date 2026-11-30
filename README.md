# App Store Region Scan

Scans the public Apple App Store lookup API for the official Claude and ChatGPT apps in the United States (`us`) and Turkey (`tr`).

The workflow runs every six hours and can also be started manually from the Actions tab. Each run uploads `report/appstore.json` as a 30-day artifact.

Tracked apps:

- Claude by Anthropic: `6473753684`, `com.anthropic.claude`
- ChatGPT: `6448311069`, `com.openai.chat`

The public lookup API exposes app metadata. It does not expose StoreKit in-app subscription product identifiers.
