# ForthRoute Return Policy Linter

`forthroute-return-policy-linter` checks structured ecommerce return policy configurations before merchants publish them on Shopify storefronts across the US, UK, and EU.

## Checks included

1. **EU & UK 14-day statutory withdrawal check:** Flags policies selling into EU or UK regions with windows shorter than 14 days.
2. **Retention levers check:** Highlights missing instant-exchange or store-credit bonus options.
3. **Dispute risk check:** Warns when restocking fees exceed 15%.

## Sample JSON input

```json
{
  "regions": ["US", "UK", "EU"],
  "return_window_days": 30,
  "offers_instant_exchange": true,
  "offers_store_credit_bonus": true,
  "restocking_fee_pct": 0
}
```

## Run locally

```bash
python lint_return_policy.py sample_policy.json
```

## Resources

- [ForthRoute](https://forthroute.io) (Shopify returns, exchanges, and automated labels)
- [Return Rate & Profit Impact Calculator](https://forthroute.io/tools/returns-cost-calculator)
- [ForthRoute vs Loop Returns Comparison](https://forthroute.io/blog/loop-returns-alternatives)

## 2026 Shopify Return Reasons & Store Credit Study (n = 890 Returns)

Across 890 real returns from 28 anonymized Shopify stores, operational errors (wrong item 28.8% + defective 17.4% = 46.2%) exceeded sizing (39.7%), and store credit retained 12x more orders than direct exchanges (24.2% vs 2.0%). Full benchmark: [https://forthroute.io/blog/shopify-returns-reasons-store-credit-study-2026](https://forthroute.io/blog/shopify-returns-reasons-store-credit-study-2026).
