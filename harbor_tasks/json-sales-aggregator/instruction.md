# JSON Sales Aggregator

You are given a JSON file at `/app/input.json` containing a list of sales records. Each record has the following fields:

- `product` (string): The name of the product sold.
- `quantity` (integer): The number of units sold.
- `unit_price` (number): The price per unit.

## Your Task

1. Read the file `/app/input.json`.
2. Aggregate the sales data by product. For each unique product, compute:
   - `total_quantity`: The sum of all `quantity` values for that product.
   - `total_revenue`: The sum of `quantity * unit_price` for each record of that product, rounded to 2 decimal places.
3. Sort the product summaries alphabetically by product name.
4. Compute the grand totals across all products:
   - `grand_total_revenue`: The sum of all `total_revenue` values, rounded to 2 decimal places.
   - `grand_total_quantity`: The sum of all `total_quantity` values.
5. Write the result to `/app/output.json` in the following format:

```json
{
  "product_summaries": [
    {
      "product": "Product Name",
      "total_quantity": 10,
      "total_revenue": 150.00
    }
  ],
  "grand_total_revenue": 150.00,
  "grand_total_quantity": 10
}
```

## Requirements

- The output must be valid JSON.
- Product summaries must be sorted alphabetically by `product` name.
- All revenue values must be rounded to 2 decimal places.
- The output file must be written to `/app/output.json`.
