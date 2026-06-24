# Data Dictionary

## fact_sales.csv
- `OrderID`: Unique transaction identifier
- `OrderDate`: Date of sale
- `CustomerID`: Foreign key to customer table
- `ProductID`: Foreign key to product table
- `RegionID`: Foreign key to region table
- `SalesChannel`: Direct, Distributor, or Online
- `Quantity`: Units sold
- `UnitPrice`: Base list price per unit
- `DiscountPct`: Applied discount percentage
- `Revenue`: Net sales amount
- `Cost`: Cost of goods sold
- `Profit`: Revenue minus cost

## dim_products.csv
- `ProductID`: Product key
- `ProductName`: Product name
- `Category`: Product category
- `UnitCost`: Cost per unit
- `UnitPrice`: List price per unit

## dim_customers.csv
- `CustomerID`: Customer key
- `CustomerName`: Customer name
- `Segment`: Enterprise, SMB, Retail, Online
- `RegionID`: Linked region

## dim_regions.csv
- `RegionID`: Region key
- `Region`: Reporting region
- `State`: State name
- `City`: Primary city

## dim_calendar.csv
- Calendar attributes for date intelligence

## returns.csv
- Returned orders and refund values

## sales_targets.csv
- Monthly revenue, profit, and order targets
