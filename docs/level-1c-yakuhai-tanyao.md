# Basics (seats, melds, yakuhai, tanyao, uncertain yaku, temporary furiten)

## Player seats and game rounds

Players are assigned winds: East, South, West, North, in this order. The move order is counterclockwise.

The game consists of several rounds: East 1, East 2, East 3, East 4, South 1, South 2, South 3, South 4 (or just E1, E2, ..., S4).

In each new round, the seats are rotated counterclockwise, so the player who was East in the very first round (E1) is:

- East in rounds E1, S1
- North in rounds E2, S2
- West in rounds E3, S3
- South in rounds E4, S4

And the East seat is taken by the player who in the very first round was:

- East - in rounds E1, S1
- South - in rounds E2, S2
- West - in rounds E3, S3
- North - in rounds E4, S4

## Melds

Players can make calls to form melds (open sets).

### Pon

If a player has two identical tiles, and any opponent discards the third copy, the player can call _pon_:

- they show these two tiles
- they take the third copy and place all three tiles in the right corner
- they rotate the left of the three tiles if the discarder is the left player, the middle - if the discarder is the player across, and the right - if the discarder is the right player
- now the hand contains 14 tiles - a pon (3 tiles) and the rest of the hand (11 tiles)
- after the turn ends, the hand must contain 13 tiles, so the player discards one tile from the hand

A pon remains in the right corner, open to everyone. It is now a fixed set and cannot be modified. So the player should complete 3 sets and a pair in the closed part of the hand.

The next turn goes to the right player. So the turn order can be changed by a pon.

### Chi

If a player has two tiles that need one more tile to form a sequence, and the previous player (the left player) discards this tile, the player can call _chi_:

- they show these two tiles
- they take the third tile and place all three tiles in the right corner
- they rotate the discarded tile and place it to the left of their own two tiles (because the discarder is the left player)
- now the hand contains 14 tiles - a chi (3 tiles) and the rest of the hand (11 tiles)
- after the turn ends, the hand must contain 13 tiles, so the player discards one tile from the hand

A chi remains in the right corner, open to everyone. It is now a fixed set and cannot be modified. So the player should complete 3 sets and a pair in the closed part of the hand.

### More about melds

A player can call any number of pon and chi in any order. After the 2nd, 3rd and 4th call, the closed part of the hand contains 7, 4 and 1 tile.

Melds are fixed. A player is not allowed to discard from the melds: they must always discard from the closed part.

The melds should be placed onto the table in the same order they were called, starting from the corner.

The tile taken for a meld is still a part of the discarder's discard and is still considered for the furiten check. That's why the called tile is rotated - to see who it was taken from.

### Chi shift (kuikae)

_Chi shift_, or _kuikae_, is a rule that prohibits certain discards **right after a call** (the next turn is fine). It's better to show examples:

- a player has two tiles !66m - they call pon !666m - they are not allowed to discard !6m right after (if they have the 4th copy)
- a player has two tiles !68m - they call chi !678m - they are not allowed to discard !7m right after
- a player has two tiles !78m - they call chi !678m or !789m - they are not allowed to discard !6m or !9m right after (so a chi shift is disallowed)
- but: a player has tiles !456789m - they call chi !345m or !456m - they are not allowed to discard !3m or !6m right after, but discarding !9m is allowed (opponents don't know if this !9m was a part of !789m or was just an isolated !9m)

Such calls usually make no sense since they don't change the hand structure.

### Advantages and disadvantages of calling

Calling makes your hand progress faster: instead of drawing a random tile from the wall, you get the tile you really need.

There are two disadvantages, though:

- since the size of the closed part becomes smaller, the discard options become more limited, and it's easier to lose a round by ron (someone might call ron on your discard)
- some yaku are not valid in an open hand

On the previous level we learned two yaku: riichi and menzentsumo. Neither of them is valid in an open hand:

- riichi by definition assumes that the player's hand is closed, so a riichi declaration is impossible with an open hand
- menzentsumo is literally 'a tsumo with a closed hand', so winning by tsumo with an open hand doesn't give the yaku menzentsumo - a player must find another yaku

On this level, we'll learn two more yaku: yakuhai and tanyao, which are valid in an open hand.

## Yaku

### Yakuhai

_Yakuhai_ is a yaku with only one requirement: to have a pon of the seat wind, the round wind or any dragon. If one of a player's sets is such a pon, they have a yakuhai.

There may be several yakuhai, and they all stack, as all yaku in the game do: in the East round the player sitting in the East seat might have a pon of East winds, and it's considered a double yakuhai: one for the seat wind, and one for the round wind. South, West and North winds don't give any yaku to such a player. But if they also have a pon of red dragons and a pon of green dragons, they have four yakuhai!

Yakuhai is a valid yaku in an open hand, and it doesn't matter which sets are open and which are closed. A player might have an open pon of green dragons and a closed pon of red dragons, and they both count as yakuhai.

Examples (East round, South player):

- !123m456pEEEWWWSS - one yakuhai (East); West is not a seat / round wind, and South is only a pair, not a set
- !123m456p77sEEESSS - two yakuhai: East and South
- !123m77sEEESSSRRR - three yakuhai: East, South and Red
- !77sEEESSSRRRGGG - four yakuhai: East, South, Red and Green

Any of these sets may be open or closed.

So the strategy to complete a yakuhai hand is very simple: just call a pon once you have a pair of yakuhai tiles (or get all three in the closed part!) - and then you can call chi and pon any number of times to reach a ready hand and win.

The total yakuhai rate in Jade Room is 39.85% (they have detailed statistics: 8.35% for seat wind, 8.11% for round wind, 7.81%, 7.79% and 7.79% for three kinds of dragons).

### Tanyao (all simples)

Another popular yaku is _tanyao_, or _all simples_.

If a player's winning hand contains only tiles from 2 to 8 (it doesn't contain any 1, 9 or honor tiles), the hand has a tanyao. Tanyao is also valid in an open hand.

Tiles from 2 to 8 are called simples, so the English name is all simples.

Example: !234888m456p33345s is a winning tanyao hand: all tiles are from 2 to 8.

Both tanyao and yakuhai stack with riichi and menzentsumo: more yaku - more points won (scoring is in the next levels). Obviously, you cannot get tanyao and yakuhai in the same hand.

The Jade Room tanyao rate is 21.59%.

## Uncertain yaku (atozuke), temporary furiten

A ready hand can have _uncertain yaku_ (this kind of ready hand is also called _atozuke_): the wait can contain both tiles that give yaku and tiles that don't.

Examples:

- !23m555678p33s + meld !444s - has the wait !14m, but !1m doesn't give any yaku, while !4m gives tanyao
- !555678p33sRR + meld !444s - has the wait !R + !3s, but !3s doesn't give any yaku, while !R gives yakuhai

Let's consider the first example (the behavior in the second example is equivalent). First of all, the player is never allowed to win on !1m, be it tsumo or ron, because they don't have yaku with !1m. The winning tile must be !4m.

There are several furiten cases here:

- if either !1m or !4m is in this player's discard (discard furiten), they are not allowed to call ron on !4m (even if it's !1m in the discard, although it gives no yaku - **the furiten rule doesn't consider yaku, only the winning structure**)
- if !1m is discarded by an opponent (or !4m is discarded and ron was skipped for some reason), the player is not allowed to call ron on !4m **until they draw a tile**. It's called _temporary furiten_ (the third and last kind of furiten). After they draw and discard, even if they discard the drawn tile, temporary furiten is reset, and they are again allowed to call ron on !4m.

Temporary furiten can be united with riichi furiten in this definition: a player is not allowed to call ron if their winning tile is discarded and ron was skipped, until they have **a legal possibility** to change their hand. So, if the player has not declared riichi, it's temporary furiten, and it's reset on a draw; if they have declared riichi, it's riichi furiten, and it stays until the end of the round, as riichi prohibits changing the hand.

Winning by tsumo is not affected by any of the furiten rules and is always allowed (as long as the player has at least one yaku!)
