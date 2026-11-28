# Sales Analysis: NZ Retail Company (January to June)

## About this project

This project looks at six months of sales data for a retail company in New Zealand. I used Python and pandas to find out how sales changed, and I wrote some simple advice for the business.

The main file is `sales_analysis.py`.

## The data

| Month | Revenue (NZD) | Products Sold |
|---|---|---|
| January | 80,000 | 400 |
| February | 85,000 | 420 |
| March | 82,000 | 410 |
| April | 95,000 | 450 |
| May | 110,000 | 500 |
| June | 130,000 | 550 |

**Revenue** means the money the company made from sales.

## What you need

- Python 3
- The pandas library

To install pandas, type this in your terminal:

```
pip install pandas
```


## How to run it

1. Save the code as `sales_analysis.py`.
2. Open your terminal in the same folder.
3. Type:

```
python sales_analysis.py
```

The answers will show on your screen.

## What the code does

**Part A: Data analysis**

| Task | What it finds |
|---|---|
| A1 | Total revenue for six months |
| A2 | Average monthly revenue |
| A3 | Month with the highest revenue |
| A4 | Month with the lowest revenue |
| A5 | Total number of products sold |
| A6 | Revenue per product for each month |
| A7 | Percentage increase in revenue from January to June |

**Part B: Trends**

| Task | What it finds |
|---|---|
| B1 | Did revenue go up every month? |
| B2 | Which month had a drop? |
| B3 | Change from February to March (dollars and percent) |
| B4 | Did products sold go up from January to June? |
| B5 | Did revenue per product go up from January to June? |

**Part C: Business interpretation**

The key findings and recommendations are written as comments at the bottom of `sales_analysis.py`.

## Results

| Task | Answer |
|---|---|
| A1 Total revenue | $582,000 |
| A2 Average monthly revenue | $97,000 |
| A3 Highest month | June ($130,000) |
| A4 Lowest month | January ($80,000) |
| A5 Total products sold | 2,730 |
| A6 Revenue per product | Jan $200.00, Feb $202.38, Mar $200.00, Apr $211.11, May $220.00, Jun $236.36 |
| A7 Revenue increase (Jan to Jun) | 62.5% |
| B1 Revenue up every month? | No |
| B2 Month with a drop | March |
| B3 Feb to Mar change | -$3,000 (-3.53%) |
| B4 Products sold went up? | Yes (+37.5%) |
| B5 Revenue per product went up? | Yes (+18.18%) |

## Key findings

1. **Sales grew a lot.** Revenue went from $80,000 in January to $130,000 in June, which is a 62.5% increase.
2. **Sales did not go up every month.** March was the only month with a drop. Revenue fell by $3,000 compared with February. After March, sales grew every month.
3. **Both selling more and earning more per product helped.** Products sold went up 37.5%, and revenue per product went up about 18.18%.

## Recommendations

1. Find out why sales dropped in March, and plan for it next year (for example, run a special offer in slow months).
2. Make sure there is enough stock before busy months, so the shop does not run out of popular products.



