"""Lint ecommerce return policy JSON configs against EU/UK rules and retention best practices."""
import argparse, json

def lint_policy(cfg: dict) -> dict:
    issues = []
    warnings = []
    window_days = int(cfg.get("return_window_days", 0))
    regions = [r.upper() for r in cfg.get("regions", [])]
    if ("EU" in regions or "UK" in regions) and window_days < 14:
        issues.append("EU and UK consumer law requires at least a 14-day statutory withdrawal window.")
    if window_days <= 0:
        issues.append("return_window_days must be a positive integer.")
    if not cfg.get("offers_instant_exchange", False):
        warnings.append("Instant exchanges are disabled; enabling variant/size exchanges typically retains more revenue than cash refunds.")
    if not cfg.get("offers_store_credit_bonus", False):
        warnings.append("Store credit bonus is disabled; offering a 5-10% credit bonus increases retained revenue.")
    if cfg.get("restocking_fee_pct", 0) > 15:
        warnings.append("Restocking fee above 15% increases customer support disputes and chargebacks.")
    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "warnings": warnings,
    }

def main():
    p = argparse.ArgumentParser(description="Lint ecommerce return policy rules.")
    p.add_argument("policy_json", help="Path to policy JSON file")
    args = p.parse_args()
    with open(args.policy_json, encoding="utf-8") as f:
        res = lint_policy(json.load(f))
    print(json.dumps(res, indent=2))

if __name__ == "__main__":
    main()
