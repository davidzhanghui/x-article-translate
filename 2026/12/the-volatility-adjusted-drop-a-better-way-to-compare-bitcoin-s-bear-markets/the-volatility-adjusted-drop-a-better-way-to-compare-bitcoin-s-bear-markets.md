# The Volatility-Adjusted Drop: A Better Way to Compare Bitcoin's Bear Markets

- **Author:** Plan C (@TheRealPlanC)
- **Published:** 2026-12-08T16:19:52.000Z
- **Source:** https://x.com/TheRealPlanC/status/2130336569177366594

![Cover](./images/cover.png)

---
Not financial advice. *This article is my own analysis and opinion, shared for informational purposes only. I could be wrong, past cycles do not guarantee what happens next, and Bitcoin can fall a long way fast. Do your own research. You are solely responsible for your own investment decisions.*

On paper, this is Bitcoin's mildest bear market ever: a 66% drop on daily closes, against 77% to 93% in every one before it.

**But that comparison is broken.**

Bitcoin moves far less per day than it used to. Account for that, and this bear market goes from the mildest to the second deepest, just behind 2018.

I first posted about this idea on Dec 5.

I hadn't seen anyone line up Bitcoin's bear markets this way before. Since then I've dug deeper, and here's what holds up.

My first version called this bear market the deepest of the five, and this article explains why I changed the method. I also tested the metric 11 different ways. In every one, it was among the three deepest.

![Figure 1](./images/figure-01.png)

## The problem with raw percentages

A smaller daily move changes what a drop means. A 66% fall in a market that moves 2.5% a day is a much bigger event than a 66% fall in a market that moves 9.1% a day.

A 66% drop is a 66% drop in dollars, and everyone has already seen that number. What it leaves out is how unusual that drop is for the market it happened in.

Back then, wild days were normal. In the 11 months before the 2011 crash, the price moved 10% or more in a single day 59 times, more than once a week. By the time the 93% fall started, anyone holding was numb to swings like that. In this cycle it has happened 7 times in four years. Today a 10% day is news.

Raw drawdowns ignore all of this. They make every bear market look milder than the one before it: 93%, 85%, 84%, 77% and now 66%. The Volatility-Adjusted Drop corrects for it.

By normal daily move I mean the standard deviation of daily log returns, the standard measure of volatility.

![Figure 2](./images/figure-02.png)

If you're finding this useful, please share and comment.

It took a lot of work to put together.

## How the metric works

The idea is the same as adjusting an old price for inflation. A dollar in 2011 is not a dollar today, and a 10% move in 2011 is not a 10% move today.

So I measure each drop in units of that cycle's normal daily move, then express it as a percentage at today's volatility.

**Adjusted drop = 1 − (Low ÷ High) ^ (today's normal daily move ÷ that cycle's normal daily move)**

High is the cycle's highest daily close, and Low is the lowest daily close after it. A cycle's normal daily move is the standard deviation of its daily log returns, from the previous cycle's low to its own low. For today's normal daily move I use the current cycle, from the last bear market's lowest daily close (Nov 9, 2022) to the latest daily close (Dec 7, 2026), since it's too early to confirm this cycle is over. It comes to 2.45%.

Take 2018. Bitcoin fell from $19,641 to $3,185, so Low ÷ High is 0.162. That cycle's normal daily move was 3.88%, and 2.45 ÷ 3.88 is 0.63. So the adjusted drop is 1 − 0.162^0.63, which is 68%.

## Where this bear market ranks

Here's the result in today's prices. Start from this cycle's highest daily close, $124,824 on Oct 6, 2025, and apply each past drop at today's volatility. The chart shows where each past bottom would sit.

![Figure 3](./images/figure-03.png)

Bitcoin's lowest daily close so far is $42,835, on Dec 5. A daily close under about $39,600 would take this bear market past 2018 and make it the deepest of the five.

## On hourly closes

The metric uses daily closes. Just to compare, I also measured each drop from the highest hourly close to the lowest. Both versions adjust for volatility the same way, using the normal daily move measured on **daily closes.**

Every drop gets a little deeper on hourly closes, and the order stays the same. This bear market is still second, and its gap to 2018 shrinks by about half.

![Figure 4](./images/figure-04.jpg)

## Why I use the whole cycle

My first version measured each cycle's volatility over a rolling year. That picks up where you are in the cycle, like the frenzy around a top. 2018's drop came right after the wildest stretch of its cycle, so the rolling year put its normal daily move at 4.8%, against 3.9% for the whole cycle. That shrank its drop to 57% instead of 68%. The metric is meant to correct for something slower: Bitcoin calming down from one cycle to the next. So I now use one number per cycle.

## The stress test: the same metric, 11 ways

There's more than one way to measure how much Bitcoin normally moves. You can use the whole cycle, just the bull market or just the bear market, or the years leading up to a top or a bottom, and you can measure daily, weekly or monthly moves. So I tried 11 different ways to see if the result holds up.

It does. Even though it's the mildest on raw percentages, this bear market ranks first in 3 of the 11, second in 7, and third in 1.

![Figure 5](./images/figure-05.png)

Averaged across all 11, it comes out second, a hair behind 2018 (65.7% vs 65.9%), the same order as the whole-cycle method.

## How to reproduce it

Anyone can check these numbers in a spreadsheet.

1. Get Bitcoin's daily closes. I use Coin Metrics community data, which starts on Jul 18, 2010.
2. Compute each day's log return: ln(close ÷ previous close).
3. Mark each bear market's lowest daily close: Nov 18, 2011, Jan 14, 2015, Dec 15, 2018, Nov 9, 2022 and, so far, Dec 5, 2026.
4. For each cycle, take the standard deviation (STDEV.S in Excel or Google Sheets) of the daily log returns from the day after the previous low through its own low. The first cycle starts where the data starts. For the current cycle, go through the latest close, since it's too early to confirm the cycle is over.
5. For each cycle, find the highest daily close before its low.
6. Apply the formula, with the current cycle's standard deviation as today's.

**Adjusted drop = 1 − (Low ÷ High) ^ (today's normal daily move ÷ that cycle's normal daily move)**

![Figure 6](./images/figure-06.png)

## The bottom line

Raw drawdowns say this is Bitcoin's mildest bear market. Measured against how much Bitcoin moves now, it is one of the deepest: second of five by the whole-cycle method, first by some others, and among the three deepest in all 11.

To be clear, this says nothing about where price will go next. The low may not be in, and it could still go deeper. But the raw percentage hides how deep this one already is.

As a full-time, unpaid Bitcoin researcher, I'm often asked how people can best support my free content.

The best way is simply to share and comment on my posts :)

I'll keep dropping articles like this, so follow along for the next one.

Thanks for all your continued support!

— Plan C

*Price data: Coin Metrics community data (CC BY-NC 4.0). Daily closes from Jul 18, 2010 to Dec 7, 2026.*
