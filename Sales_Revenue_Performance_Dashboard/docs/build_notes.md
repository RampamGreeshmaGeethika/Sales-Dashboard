# Build Notes

## Recommended model
Use a star schema with `FactSales` in the center and the following dimensions:
- `Calendar`
- `DimProducts`
- `DimCustomers`
- `DimRegions`

Keep `Returns` and `SalesTargets` as support tables linked to the fact and calendar structures.

## Recommended formatting
- Revenue, Cost, Profit, ReturnAmount: Currency
- DiscountPct, Margin, Growth, Return Rate: Percentage with 1 or 2 decimals
- Orders and Quantity: Whole number

## Storyline
Start with high-level revenue and profit results, then let the user drill into:
- Which products drive sales
- Which regions outperform targets
- Which segments are most profitable
- Where returns are affecting margins
