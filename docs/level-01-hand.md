# Hand

## Tiles

Mahjong is played with tiles. Tiles are like playing cards, but physically they are 3D objects.

In riichi mahjong, there are 136 tiles in total. In other mahjong variants, there may be additional tiles or some tiles may be excluded, but the basic concept is the same for all of them. In this guide, we will focus on riichi mahjong only, and where we say mahjong, we will mean riichi mahjong from now on.

There are three suits, 9 kinds of tiles in each suit:

- man (`1m` ... `9m`)
- pin (`1p` ... `9p`)
- sou (`1s` ... `9s`)

And 7 kinds of tiles that don't belong to any suit (honor tiles):

- winds (East, South, West, North, or just `E`, `S`, `W`, `N`)
- dragons (Green, Red, White, or just `G`, `R`, `Wh`)

Each tile exists in 4 copies. So the total number of tiles is `(9 * 3 + 7) * 4 = 136`.

## Sets and pairs

Tiles can be grouped into sets and pairs:

- a sequence is a set of three tiles of the **same** suit with the **consecutive** numbers:
    - `123m` is a set of tiles `1m`, `2m`, `3m`
    - `345s` is a set of tiles `3s`, `4s`, `5s`
    - `912p` is **NOT** a set - numbers cannot be cyclically enclosed
- a triplet is a set of three **identical** tiles (`444m`, `EEE`, `GGG`, but **NOT** `4m4p4s` or `GRWh`)
- a pair is two **identical** tiles (`44m`, `EE`, `GG`, but **NOT** `4m4p` or `GR`)

## Game process

Mahjong is played by 4 players. The game consists of several rounds. In each round, each player receives a hand of 13 tiles. Then players make their turns one by one.

The turn is a sequence of the following actions:

- draw one (random) tile from the wall (an analogue of a card deck)
- see if they have a winning hand, if they do, they may declare a win, and the round ends
- if they don't (or they don't want to declare a win for some reason), discard one tile publicly (they may discard the tile they have just drawn, or any other tile from the hand)

If only 14 tiles remain in the wall, and nobody has declared a win, the round ends with an exhaustive draw. So, the total number of draws is 70 (`13 * 4 + 70 + 14 == 136`).

## Winning hand

A winning hand contains exactly four sets and one pair. Each tile must belong to exactly one group (set or pair). The kinds of the sets don't matter (there may be `S` sequences and `T` triplets, where `S + T == 4`).

For example, these are winning hands:

- `123789m444pGGGEE` - sets `123m`, `789m`, `444p`, `GGG` and a pair `EE`
- `223344m455556p33s` - sets `234m` and `234m`, set `456p`, set `555p` and a pair `33s`
- `11112222333344s` - sets `111s`, `222s`, `333s`, `123s` and a pair `44s`

Note that tiles may be distributed among sets in a very tricky way!

[//]: # (There are two exceptions, see Seven Pairs and Thirteen Orphans)
