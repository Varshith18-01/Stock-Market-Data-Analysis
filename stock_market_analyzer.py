"""DVP PBL: stock-market analysis with saved charts and an interactive dashboard."""
from pathlib import Path
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import RadioButtons
import seaborn as sns

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"
TRADING_DAYS = 252
sns.set_theme(style="whitegrid")

def load_data(path=ROOT / "stock_data.csv"):
    df = pd.read_csv(path, parse_dates=["date"])
    df = df.drop_duplicates(["date", "symbol"]).dropna(subset=["date","symbol","close"])
    df = df[df.close > 0].sort_values(["symbol","date"]).reset_index(drop=True)
    df["daily_return"] = df.groupby("symbol").close.pct_change() * 100
    df["month"] = df.date.dt.to_period("M").astype(str)
    return df

def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, dpi=150, bbox_inches="tight")

def indicators(d):
    d = d.copy()
    d["SMA20"] = d.close.rolling(20).mean()
    d["SMA50"] = d.close.rolling(50).mean()
    delta = d.close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    d["RSI"] = 100 - 100 / (1 + gain / loss)
    sd = d.close.rolling(20).std()
    d["upper"], d["lower"] = d.SMA20+2*sd, d.SMA20-2*sd
    d["rolling_volatility"] = d.daily_return.rolling(30).std() * np.sqrt(TRADING_DAYS)
    return d

def summary(df):
    grouped = df.groupby("symbol")
    result = grouped.daily_return.agg(mean_daily_pct="mean", best_day_pct="max", worst_day_pct="min")
    result["volatility_pct"] = grouped.daily_return.std() * np.sqrt(TRADING_DAYS)
    result["total_return_pct"] = (grouped.close.last() / grouped.close.first() - 1) * 100
    return result.round(2)

def analyses(df):
    d = indicators(df[df.symbol == "TCS"].set_index("date"))
    fig, ax = plt.subplots(figsize=(10,5))
    d[["close","SMA20","SMA50"]].plot(ax=ax)
    ax.set(title="TCS closing price and moving averages", ylabel="INR")
    save(fig,"price_trend.png")
    fig, ax = plt.subplots()
    sns.histplot(df.daily_return.dropna(), bins=60, kde=True, ax=ax)
    ax.set(title="Daily return distribution", xlabel="Daily return (%)")
    save(fig,"returns_distribution.png")
    stats = summary(df)
    fig, ax = plt.subplots()
    ax.scatter(stats.volatility_pct, stats.total_return_pct)
    for s,r in stats.iterrows():
        ax.annotate(s,(r.volatility_pct,r.total_return_pct),xytext=(4,4),textcoords="offset points")
    ax.set(title="Risk vs return", xlabel="Annualised volatility (%)", ylabel="Total return (%)")
    save(fig,"risk_return.png")
    fig,(a,b)=plt.subplots(1,2,figsize=(12,5))
    (df.groupby("month").volume.sum()/1e6).plot.bar(ax=a,color="#149b92")
    a.set(title="Monthly volume (millions)", xlabel="")
    a.tick_params(axis="x",labelsize=7)
    close=df.pivot(index="date",columns="symbol",values="close")
    (100*close/close.iloc[0]).plot(ax=b,title="Growth of INR 100 (simulated)")
    save(fig,"volume_growth.png")
    d=indicators(df[df.symbol=="INFY"].set_index("date"))
    fig,(a,b)=plt.subplots(2,1,figsize=(10,7),sharex=True)
    a.plot(d.index,d.close,label="Close")
    a.fill_between(d.index,d.lower.to_numpy(dtype=float),d.upper.to_numpy(dtype=float),alpha=.2,label="Bollinger Bands")
    a.legend()
    b.plot(d.index,d.RSI); b.axhline(70,color="red",ls="--"); b.axhline(30,color="green",ls="--")
    b.set(title="RSI (14 days)",ylim=(0,100))
    save(fig,"rsi_bollinger.png")
    corr=df.pivot(index="date",columns="symbol",values="daily_return").corr()
    fig,ax=plt.subplots(figsize=(7,6))
    sns.heatmap(corr,annot=True,fmt=".2f",vmin=-1,vmax=1,cmap="coolwarm",ax=ax)
    ax.set_title("Daily return correlation")
    save(fig,"correlation_heatmap.png")
    print(stats); print(corr.round(2))

def dashboard(df, show=True):
    fig,axes=plt.subplots(2,2,figsize=(14,8))
    fig.subplots_adjust(left=.19,hspace=.36,wspace=.26,bottom=.13)
    fig.suptitle("Stock Market Data Analysis | Simulated dataset")
    options=sorted(df.symbol.unique())
    radio=RadioButtons(fig.add_axes([.02,.49,.13,.27]),options)
    def update(sym):
        d=indicators(df[df.symbol==sym].set_index("date"))
        a,b,c,e=axes.ravel()
        for ax in axes.ravel(): ax.clear()
        d[["close","SMA50"]].plot(ax=a,title=sym+" closing price",ylabel="INR")
        d.daily_return.plot.hist(ax=b,bins=40,title="Daily return (%)",color="#149b92")
        (d.groupby("month").volume.sum()/1e6).plot.bar(ax=c,title="Monthly volume (millions)",color="#149b92")
        c.tick_params(axis="x",labelsize=7); c.set_xlabel("")
        d.rolling_volatility.plot(ax=e,title="30-day annualised volatility (%)",color="#e18c40")
        fig.canvas.draw_idle()
    radio.on_clicked(update)
    update(options[0])
    save(fig,"dashboard.png")
    if show: plt.show()

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--no-show",action="store_true",help="Save charts without displaying windows")
    args=parser.parse_args()
    data=load_data()
    print("Clean data shape:",data.shape); print(data.head())
    analyses(data); dashboard(data,not args.no_show)
