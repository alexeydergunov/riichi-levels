# Basics (exhaustive draw, dealer repeat, honba)

## Exhaustive draw

Sometimes it happens that nobody has won in a round. Such a situation is called an _exhaustive draw_.

After an exhaustive draw, players make payments depending on whether they have a ready hand or not:

- if everyone has a ready hand or nobody has a ready hand, no payments are made
- if one player has a ready hand, the others pay this player 1000 points
- if two players have a ready hand, the two other players pay them 1500 points (not to both: A pays C, B pays D)
- if three players have a ready hand, the fourth player pays each of them 1000 points.

So, if the payments are made, the total sum of all transactions is 3000 points.

### Ready hand at draw

For a ready hand to be valid at an exhaustive draw, at least one of the waiting tiles must not be in the player's own hand.

For example, these hands are **not** considered ready:

- !2235m + melds !444m, !456m, !345s (all copies of !4m are in the player's hand)
- !RRRR + any three melds (all copies of !R are in the player's hand)
- !R + meld !RRR + any three melds (all copies of !R are in the player's hand)
- !1111234444m678s (the wait is !14m, and all copies are in the player's hand)

So a player needs at least one waiting tile that is not in their hand. It's fine if it's located in other players' melds, in any discard (even their own), or is a dora indicator tile.

## Dealer repeat

A mahjong game is not limited to exactly 8 rounds. Previously it was said that the game lasts eight rounds: from E1 to S4. That's not always true: there may be _dealer repeats_ (which are also called _renchan_).

The round is repeated (and the dealer keeps their position for the repeated round) if:

- the dealer has won the hand (in case of a double or triple ron, the dealer is one of the winners)
- the dealer has a ready hand at an exhaustive draw

The number of repeats is added to the round name. For example, after round E1, if there are repeats, they are called E1-1, E1-2, and so on. When the repeat streak ends, the next round is E2.

## Honba

_Honba_ is an additive modifier to the hand score. At the beginning, honba is 0. It is increased by 300 every time the dealer wins the round or an exhaustive draw happens. If this doesn't happen, honba is reset back to 0.

Note that it's not the same as a dealer repeat: honba is increased on an exhaustive draw even if the dealer doesn't have a ready hand.

So, for example, look at this sequence of rounds:

- E1. The dealer wins. Honba becomes 300, a repeat happens, the next round is E1-1.
- E1-1. Exhaustive draw, the dealer has a ready hand. Honba becomes 600, a repeat happens, the next round is E1-2.
- E1-2. Exhaustive draw, the dealer doesn't have a ready hand. Honba becomes 900, no repeat, the next round is E2.
- E2. The dealer wins. For this win, they get an additional 900 points. Honba becomes 1200, a repeat happens, the next round is E2-1.
- E2-1. A non-dealer wins. They get an additional 1200 points. Honba is reset to 0, the next round is E3.
- E3. A non-dealer wins. Honba stays 0, the next round is E4.
