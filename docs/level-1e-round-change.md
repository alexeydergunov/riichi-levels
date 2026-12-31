# Basics (exhaustive draw, dealer repeat, honba)

## Exhaustive draw

Sometimes it happens that nobody has won in a round. Such situation is called _exhaustive draw_.

After exhaustive draw, players make payments depending on whether they have a ready hand or not:

- if everyone has ready hand or nobody has ready hand, no payments are made
- if one player has ready hand, others pay this player 1000 points
- if two players have ready hand, two other players pay them 1500 points (not to both: A to C, B to D)
- if three players have ready hand, the fourth player pays everyone 1000 points.

So, if the payments are done, the total sum of all transactions is 3000 points.

### Ready hand at draw

For a ready hand to be valid at exhaustive draw, at least one of the wait tiles must not be in the player's own hand.

For example, these hands are **not** considered ready:

- `2235m` + melds `444m`, `456m`, `345s` (all `4m` are in the player's hand)
- `RRRR` + any three melds (all `R` are in the player's hand)
- `R` + meld `RRR` + any three melds (all `R` are in the player's hand)
- `1111234444m678s` (wait is `14m`, and all copies are in the player's hand)

So a player needs are least one waiting tile to be not in their hand. It's fine if it's located in other player's melds, in any discard (even their own), or is a dora indicator tile.

## Dealer repeat

A mahjong game is not limited to exactly 8 rounds. Previously it was said that the game lasts eight rounds: from E1 to S4. It's not always true, there may be _dealer repeats_ (which are also called _renchan_).

The round is repeated (and the dealer saves their position for the repeated round), if:

- the dealer has won the hand (in case of double or triple ron, the dealer is one of the winners)
- the dealer has ready hand at exhaustive draw

The number of repeats is added to a round name. For example, after round E1, if there are repeats, they are called E1-1, E1-2, and so on. When repeat streak is ended, the next round would be E2.

## Honba

_Honba_ is an additive modifier to the hand score. At the beginning, honba is 0. It is increased by 300 every time, when dealer wins the round or exhaustive draw happens. If it doesn't happen, it is reset back to 0.

Note, that it's not the same as dealer repeat: honba is increased on exhaustive draw even if the dealer doesn't have ready hand.

So, for example, look at this sequence of rounds:

- E1. Dealer wins. Honba becomes 300, repeat happens, next round is E1-1.
- E1-1. Exhaustive draw, dealer has ready hand. Honba becomes 600, repeat happens, next round is E1-2.
- E1-2. Exhaustive draw, dealer doesn't have ready hand. Honba becomes 900, no repeat, next round is E2.
- E2. Dealer wins. For this win, they get additional 900 points. Honba becomes 1200, repeat happens, next round is E2-1.
- E2-1. Non-dealer wins. They get additional 1200 points. Honba is reset to 0, next round is E3.
- E3. Non-dealer wins. Honba stays 0, next round is E4.
