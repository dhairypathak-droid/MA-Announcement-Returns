# Project Name: MA-Announcement-Returns
# Focus Question: Do buyers gain or lose value when announcing a big acquisition?
This is an interesting question that I wanted explore. While reading news and artciles about mergers and acquisition taking place, it often becomes necessary to understand the market's reaction and opinion towards these events. As evident from this project, not everytimes does the market and shareholders react positively to a firm announcing its merger or acquisition with another. This project takes 30 of the biggest acquisition since 2015 and tries to understand how the break out of the acquisition news impacts the buyer value (share price). 
An important aspect of this project is that I have also included news of mergers and acquisition that later fell through. This inclusion helps avoid survivorship bias as on the day the news came out, investors couldn't know which deals would succeed, so leaving out the failed ones would have skewed the result. Five of the 30 deals in the sample later collapsed. 

Across 30 major deals from 2015 to 2025, the buyer's shares underperformed the market by **3.3% on average** around the news. **22 of 30** buyers
did worse than the market, with no recovery within 10 trading days.

# Method
- **Deals:** 30 of the largest deals signed between 2015 and 2025 with a listed buyer, including ones that later collapsed. The list was fixed before looking at any prices.
- **Day 0:** the first trading day the market could react to the first credible news of the deal, which is often earlier than the official announcement.
- **Abnormal return:** the buyer's % change minus its market index's % change (S&P 500, STOXX Europe 600 or Nikkei 225).
- **Main window:** 1 trading day before to 1 day after day 0.
- **Check:** ending one day later gives approximately the same result (-3.4%).

## Limitations
- 30 deals is a small sample, and about 30% of them are in healthcare.
- It assumes each share normally moves in line with its index (no beta adjustment).
- Other news may have came out in the same days, such as earnings or a stock split.


Prices come from Yahoo Finance through `yfinance`.

