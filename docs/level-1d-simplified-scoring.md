# Basics (simplified scoring, dora, ura-dora)

## Han

_Han_ is the measure of hand value. Each yaku has its own cost. All the yaku we have learned so far have the same cost: 1 han.

Each player starts the game with 25000 points. After each round, some transactions take place. The East player (also called the _dealer_) earns 1.5x more, but pays 2x more by tsumo.

## Simplified scoring table

Han are converted to points by this table (X / Y means: X from the dealer, Y from the others):

| Han   | Ron, not-dealer | Tsumo, not-dealer | Ron, dealer | Tsumo, dealer |
|-------|-----------------|-------------------|-------------|---------------|
| 1     | 1000            | 500 / 300         | 1500        | 500 each      |
| 2     | 2000            | 1000 / 500        | 3000        | 1000 each     |
| 3     | 4000            | 2000 / 1000       | 6000        | 2000 each     |
| 4-5   | 8000            | 4000 / 2000       | 12000       | 4000 each     |
| 6-7   | 12000           | 6000 / 3000       | 18000       | 6000 each     |
| 8-10  | 16000           | 8000 / 4000       | 24000       | 8000 each     |
| 11-12 | 24000           | 12000 / 6000      | 36000       | 12000 each    |
| 13+   | 32000           | 16000 / 8000      | 48000       | 16000 each    |

If the player is below zero, the game ends. If the player has less than 1000 points, they cannot declare riichi.

A 13+ han hand or a dealer's 11+ han hand can immediately kill a player!

If a player wins by ron, all the points are paid by the discarder. If several players win on the same discard (double / triple ron), the discarder pays every winner.

If a player wins by tsumo, all the other players pay the winner according to the table.

If the player wins with riichi, their bet (1000 points) is returned. If another player wins, the riichi bet goes to the winner. If the round is drawn, the bet stays for the next round.

Note that this is a simplified table. Real scoring is a bit more complicated and will be learned in the next levels.

## Dora

The last 14 tiles (that are not drawn) form the _dead wall_. One of the tiles in the dead wall is revealed - it becomes the _dora indicator_. The next tile in this suit becomes _dora_:

- If the indicator is !1m - the dora is !2m, and so on: !2m -> !3m, ..., !8m -> !9m, and it wraps around: !9m -> !1m, the same for the other two suits
- If the indicator is a wind, the sequence is !E -> !S -> !W -> !N -> !E (the same as the player seats)
- If the indicator is a dragon, the sequence is !Wh -> !G -> !R -> !Wh (the English language gives the correct order: !GRWh, as well as the flags of Bulgaria and Hungary)

Additionally, there may be three red fives in the game: one in each suit (they are denoted !0m, !0p, !0s instead of !5m, !5p, !5s). If the game is played with red fives, each red five is also a dora. If the indicator is a four, a red five is a double dora: one because of the indicator, and one because of being red.

Each dora tile in the hand gives +1 han to the hand value, but **doesn't give yaku**. A player cannot win with dora alone.

So the hand with riichi + tanyao has the same cost as riichi + 1 dora: both cost 2 han.

If the player wins with riichi, the additional _ura-dora_ indicator is revealed (it's located under the main dora indicator in the wall). So the player who won with riichi might get more dora in their hand and increase the number of han. The dora and ura-dora indicators can be equal; in this case the tile they point at becomes a double dora, and if it's also a red five - a triple dora!
