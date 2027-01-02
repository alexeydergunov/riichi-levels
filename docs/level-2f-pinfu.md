# Common yaku - pinfu

The last yaku on this level. It's very common (Jade Room rate is 20.71%), but is usually hard to understand, so we put it in the end of Level 2 section.

## Pinfu

A hand has _pinfu_, if it satisfies **all** the following conditions:

- it must be **closed**
- all sets must be **sequences** (not triplets)
- a pair must be **either a pair of digits, or a pair of non-yakuhai honors** (not a pair of seat winds, round winds or dragons)
- the final wait must be a **2-sided sequence wait**

Suppose the player takes the West seat, and it's East round now. Then (the winning tile is after a '+' sign),

these are pinfu hands:

- !23678m234p56799s + !1m (all sequences, pair of digits, 2-sided sequence wait !23m)
- !23678m234p567sNN + !1m (!N is a valid pair - not a seat/round wind)
- !23678m223344p99s + !1m (+iipeikou)
- !23445567m234p99s + !3m (the wait is !36m)
- !23456m234p56799s + !1m (the wait is !147m, all of them are valid: can be viewed as !23m + !456m or !234m + !56m)

and these are not:

- !23678m234p567sEE + !1m (pair of round winds)
- !23678m234p567sWW + !1m (pair of seat winds)
- !23678m234p567sRR + !1m (pair of dragons)
- !12678m234p56799s + !3m (the final wait shape !12m is not 2-sided)
- !13678m234p56799s + !2m (the final wait shape !13m is not 2-sided)
- !123678m234p5679s + !9s (the final wait shape !9s is not 2-sided)
- !1234678m234p567s + !1m (the final wait shape !1234m has two winning tiles, but is not a sequence wait, it is in fact a pair wait !1m)

It can happen that some waits give pinfu and some are not:

- !2345567m234p567s + !5m - is pinfu (!234m + !55m + final wait shape !67m)
- !2345567m234p567s + !8m - is pinfu (!234m + !55m + final wait shape !67m)
- !2345567m234p567s + !2m - not a pinfu (can be only viewed as !2m + !345m + !567m, not a 2-sided sequence wait)

The player **must** count the hand by its **maximal value**. Yaku must only be counted **after** the division for 4 sets and a pair. For example, this hand does not have pinfu:

- !123m123p1123344s + !2s

It can be viewed in two ways:

- !123m + !123p + !11s + !234s + (!34s + !2s) - this is a valid pinfu hand, but:
- !123m + !123p + !123s + !44s + (!13s + !2s) - this is not a pinfu (the final wait shape is !13s), but it contains sanshoku (!123m + !123p + !123s) and iipeikou (!123s + !123s) instead, which is 2 han more, so this division must be used.

Basically, pinfu is very often combined with riichi, so learning it this late almost doesn't affect the gameplay.
