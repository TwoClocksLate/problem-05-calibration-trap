# Problem #5: The Calibration Trap

![The Calibration Trap setup: contract price 0.50, cautious belief 0.55, true chance 0.60, confident belief 0.70 — and bigger stakes swing the bankroll harder in both directions](figure-setup.png)

You found a mispriced coin flip. A contract pays 1 if an event
happens and 0 if it doesn't. The market sells it for c = 0.50, as if
it were a fair coin — but you know the true chance is p = 0.60.
Better still, the same contract is offered again every round,
forever. How much of your bankroll should you stake each round?

Betting everything sounds tempting: you're getting the better of the
odds, after all. But one bad round and there's no bankroll left to
compound. Betting a tiny sliver is safe but wastes the edge. Somewhere
in between is a sweet spot, and finding it is the whole game.

Make it concrete. Each round you stake a fraction x of your current
bankroll buying contracts at price c. If the event happens (true
probability p), each contract pays 1, so your bankroll is multiplied
by 1 + x(1−c)/c. If it doesn't, the contracts are worthless and your
bankroll is multiplied by 1 − x. Then the next round starts, with
whatever you have left.

Because the bankroll compounds, what matters in the long run is not
the average multiplier but the average *log* multiplier — logs turn
compounding into adding, so by the law of large numbers your bankroll
after n rounds is typically about exp(n·g(x)), where

g(x) = p·log(1 + x(1−c)/c) + (1−p)·log(1−x).

Maximising g is called Kelly sizing: the stake that grows a bankroll
fastest in the long run. Three questions:

1. In general — price c, true probability p > c — what's the
   growth-optimal stake x* as a function of p and c? And what's the
   best growth rate g(x*) you can achieve? (Bonus: it has a name you
   may recognise from information theory.)
2. Numbers: c = 0.50, p = 0.60. How much do you stake each round,
   and how fast does the bankroll typically grow?
3. Now the trap. You don't actually know p = 0.60 — you have a
   *belief*, p_hat, and you size your stake by Kelly on that belief.
   Suppose you believe p_hat = 0.55 (cautious), or p_hat = 0.70
   (confident). In each case, what stake do you choose, and what
   growth rate do you actually get at the true p = 0.60? Are the two
   mistakes equally costly? And how confident would you have to be —
   what p_hat — before your growth turns negative despite the real
   edge?

## Simulator

`sim.py` implements exactly the process above — simulation only, no
closed form. Run it with:

```
python3 sim.py
```

Beat the closed form if you can. Solution in seven days, next problem
Monday.

## How to submit

Post your solution in the comments on the Substack post, or open an
issue on this repo with your derivation or code. Best approaches get
featured in the solution post in seven days.

Full problem post: https://twoclockslate.substack.com
