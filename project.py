import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt 

deals = pd.read_csv("deals.csv", parse_dates=["day0", "announced"])

def abnormal_return(prices, ticker, index, start_row, end_row):
    change_in_stock = ((prices[ticker].iloc[end_row] - prices[ticker].iloc[start_row]) / prices[ticker].iloc[start_row]) * 100
    change_in_index = ((prices[index].iloc[end_row] - prices[index].iloc[start_row]) / prices[index].iloc[start_row]) * 100
    return float(change_in_stock - change_in_index)

result = []
result_check = []
paths = []
for i, deal in deals.iterrows():
    #Main result: Day -1 to +1 
    day0 = deal["day0"]
    ticker = deal["ticker"]
    index = deal["index"]
    start_date = day0 - pd.Timedelta(days=20)
    end_date = day0 + pd.Timedelta(days=30)
    prices = yf.download([ticker, index], start = start_date, end = end_date)["Close"]
    prices = prices.dropna()
    day0_row = prices.index.get_loc(day0)
    day_plus_one = day0_row + 1
    day_minus_two = day0_row -2
    day_plus_two = day0_row + 2
    result.append(abnormal_return(prices, ticker, index, day_minus_two, day_plus_one))

    #2nd Result abnormal_check, Day -1 to +2
    result_check.append(abnormal_return(prices, ticker, index, day_minus_two, day_plus_two))
 
    #Checking for overall trends before and after the news breakout 
    day_minus_six = day0_row - 6
    path = []
    for d in range(-5, 11):
        row = day0_row + d
        path.append(abnormal_return(prices, ticker, index, day_minus_six, row))
    paths.append(path)

aver = sum(result) / len(result)
print("Average, day -1 to +1L", round(aver, 2))
aver_check = sum(result_check) / len(result_check)
print("Average, day -1 to +2", round(aver_check, 2))
avg_path = pd.DataFrame(paths).mean()
avg_path.index = range(-5,11)
print(avg_path)
deals["abnormal"] = result
deals["abnormal-2 day check"] = result_check
print(deals[["buyer", "target", "abnormal", "abnormal-2 day check"]].sort_values("abnormal"))
deals.to_csv("results.csv", index=False)

# Creating the charts and figures
chart = deals.sort_values("abnormal", ascending=False)
labels = chart["buyer"] + " - " + chart["target"]
colors = []
for value in chart["abnormal"]:
    if value < 0:
        colors.append("#e34948")
    else:
        colors.append("#2a78d6")

plt.figure(figsize=(9,9))
bars = plt.barh(labels, chart["abnormal"], color=colors, height=0.7)
plt.bar_label(bars, fmt="%.1f", padding=3)
plt.axvline(0, color="gray", linewidth=1)
plt.xlim(-19, 19)
plt.margins(y=0.01)
plt.xlabel("Buyer's return compared with the market, day -1 to +1 (%)")
plt.title("22 of 30 buyers did worse than the market", loc="left")
plt.savefig("deals.png", dpi=200, bbox_inches="tight")
plt.show()

plt.figure(figsize=(9, 5))
plt.plot(avg_path.index, avg_path.values, color="#2a78d6", linewidth=2, marker="o")
plt.axhline(0, color="gray", linewidth=1)
plt.axvline(0, color="gray", linewidth=1, linestyle="--")
plt.text(0.15, 0.15, "News comes out", color="dimgray")
plt.xticks(range(-5, 11))
plt.ylim(-5, 1)
plt.xlabel("Trading days from the news (0 = first day the market could react)")
plt.ylabel("Average return compared with the market (%)")
plt.title("Buyers' shares fall on deal news and don't recover within 10 days", loc="left")
plt.savefig("path.png", dpi=200, bbox_inches="tight")
plt.show()