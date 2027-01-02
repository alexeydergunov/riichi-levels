# Basics (tiles, game process, winning hand structure)

## Tiles

Mahjong is played with _tiles_. Tiles are like playing cards, but physically they are 3D objects.

In riichi mahjong, there are 136 tiles in total. In other mahjong variants, there may be additional tiles or some tiles may be excluded, but the basic concept is the same for all of them. In this guide, we will focus on riichi mahjong only, and from now on, when we say mahjong, we mean riichi mahjong.

There are three _suits_, 9 kinds of tiles in each suit (numbers from 1 to 9):

- man (!123456789m - Japanese characters for 1...9)
- pin (!123456789p - 1...9 dots)
- sou (!123456789s - 1 is a bird, and the rest are 2...9 bamboo sticks)

And there are 7 kinds of tiles that don't belong to any suit (honor tiles, or just _honors_):

- winds (!ESWN - East, South, West, North, or just E, S, W, N)
- dragons (!GRWh - Green, Red, White, or just G, R, Wh)

Each tile exists in 4 copies. So the total number of tiles is `(9 * 3 + 7) * 4 = 136`.

## Sets and pairs

Tiles can be grouped into _sets_ and _pairs_:

- a _sequence_ is a set of three tiles of the **same** suit with **consecutive** numbers:
    - !123m is a set of tiles !1m, !2m, !3m
    - !345s is a set of tiles !3s, !4s, !5s
    - !912p is **NOT** a set - numbers do not wrap around from 9 to 1
- a _triplet_ is a set of three **identical** tiles (!444m, !EEE, !GGG, but **NOT** !4m4p4s or !GRWh)
- a _pair_ is two **identical** tiles (!44m, !EE, !GG, but **NOT** !4m4p or !GR)

## Game process

Mahjong is played by 4 players. The game consists of several _rounds_. In each round, each player receives a _hand_ of 13 tiles. Then the players take their turns one by one.

A turn is a sequence of the following actions:

- _draw_ one (random) tile from the _wall_ (an analogue of a card deck)
- see if they have a winning hand; if they do, they may declare a win, and the round ends
- if they don't (or they don't want to declare a win for some reason), _discard_ one tile publicly (they may discard the tile they have just drawn, or any other tile from the hand)
- after the discard, there may be additional actions from opponents, but we'll omit them on this level

Note that both at the beginning and at the end of the turn, the player's hand contains 13 tiles (but after the turn has ended, one of the tiles in the hand may have been replaced).

If only 14 tiles remain in the wall, and nobody has declared a win, the round ends with an exhaustive draw. So, the total number of draws is 70 (`13 * 4 + 70 + 14 == 136`).

## Winning hand structure

A winning hand contains exactly four sets and one pair (`4 * 3 + 2 == 14` tiles). Each tile must belong to exactly one group (set or pair). The kinds of sets don't matter (there must be `S` sequences and `T` triplets, where `S + T == 4`).

For example, these are winning hands:

- !123789m444pGGGEE - sets !123m, !789m, !444p, !GGG and the pair !EE
- !223344m455556p33s - sets !234m and !234m, set !456p, set !555p and the pair !33s
- !11112222333344s - sets !111s, !222s, !333s, !123s and the pair !44s

Note that tiles may be distributed among sets in a very tricky way!

This structure (4 sets and a pair), however, is not the only requirement for a winning hand. There is one more, but we'll keep it for the next levels.

[//]: # (TODO: There are two exceptions, see Seven Pairs and Thirteen Orphans)

This is a valid subset of mahjong rules, but it is highly recommended to learn more levels to actually start playing meaningful games.
