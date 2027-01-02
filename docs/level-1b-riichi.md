# Basics (ready hand, win types, yaku, riichi, furiten)

## Ready hand (tenpai)

A _ready hand_, or _tenpai_, is a state of the player's hand (13 tiles) where adding one (the 14th) tile gives the hand a winning structure. Any tile that completes the ready hand is called a _winning tile_, and the union of all winning tiles (there may be more than one) is called a _wait_.

Examples:

- !123678m46p67899s is a ready hand. The wait is !5p, and !5p is a winning tile.
- !123678m56p67899s is a ready hand. The wait is !47p, so both !4p and !7p are winning tiles.
- !123678m55p67899s is a ready hand. The wait is !5p9s, so both !5p and !9s are winning tiles.
- !123678m23456p99s is a ready hand. The wait is !147p, so all of !1p, !4p and !7p are winning tiles.
- !123678m23444p99s is a ready hand. The wait is !14p9s, so all of !1p, !4p and !9s are winning tiles.
- !123678m3444p678s is a ready hand. The wait is !235p, so all of !2p, !3p and !5p are winning tiles.

## Win types

To win, the player must have a ready hand.

There are two ways to win a round in mahjong: _tsumo_ and _ron_.

### Tsumo

Tsumo is a win by self-draw. At the start of their turn, a player has a hand of 13 tiles. The player draws the 14th tile, and at this moment the hand is checked for a winning structure. If the hand indeed has the winning structure, the player may declare tsumo: they say 'tsumo', show the tile they have just drawn and then open the rest of the hand.

### Ron

Ron is a win after another player's discard. If an opponent has just discarded a tile, and the player's hand (which is 13 tiles at the moment) together with the discarded tile (the 14th one) has the winning structure, the player may declare ron: they say 'ron' and open their hand.

## Yaku

Besides consisting of 4 sets and a pair, a winning hand has one more requirement: it must contain **at least one** _yaku_.

A yaku is either:

- a pattern in the hand (the hand consists of certain kinds of tiles, or contains certain sets)
- or an event that happened in the game, giving the player the possibility to declare a win.

The first kind is more or less understandable. For example, there are yaku that look like 'a hand must contain only tiles `a1,a2,...aN` and must not contain any of the tiles `b1,b2,...bM`', but we'll talk about them later.

The second kind is more obscure. On this level, we will learn the most common yaku of this kind (and not only of this kind, but in the game in general), which gave the game its name - _riichi_.

### Riichi

If a player who has just drawn the tile:

- has a _closed hand_ (has not made any calls - calls are learned in the next levels, so on this level players don't make calls and all hands are closed)
- and after discarding has a ready hand

they may declare riichi:

- say 'riichi'
- discard a tile (so that the remaining 13 tiles in the hand form a ready hand), rotating it 90 degrees
- put a 1000-point stick in front of their discard zone (we'll learn about scoring in the next levels)

After riichi is declared, the player must not replace any tiles in their hand (they must discard the tiles they draw).

The riichi declaration **is** a yaku - now this player is able to declare a win.

In Mahjong Soul's Jade Room (where the most players play), the rate of winning hands with riichi is 42.92%. Later in this guide, for every yaku we'll publish their rates in Jade Room.

### Menzentsumo (fully concealed hand)

_Menzentsumo_, or _fully concealed hand_, is also a yaku: it is a tsumo with a closed hand (once again, calls are learned in the next levels, so on this level all hands are closed). That is how players were able to win on the previous level.

All yaku stack in this game. So, how do these two work together?

- if a player has declared riichi and wins by ron, they get one yaku: riichi
- if a player has declared riichi and wins by tsumo, they get two yaku: riichi and menzentsumo
- if a player has not declared riichi and wins by tsumo, they get one yaku: menzentsumo
- if a player has not declared riichi, they cannot win by ron, because they have no yaku! If someone discards their winning tile, they must stay silent and not react.

More yaku is better - the _cost_ of the hand depends on how many yaku the hand has. We'll learn about scoring in the next levels.

In Jade Room, the rate of menzentsumo is 22.95%.

## Furiten

_Furiten_ is a rule that forbids declaring ron in some situations.

For now, there are two kinds of furiten:

- _discard furiten_: if **at least one** of the player's waits has been previously discarded by this player, they are not allowed to declare ron (**at all**, on **any** tile).
- _riichi furiten_: if a player has declared riichi, and then skipped **any** of their winning tiles, they are not allowed to declare ron (**at all**, on **any** tile).

So, the only way to win in furiten is by tsumo.
