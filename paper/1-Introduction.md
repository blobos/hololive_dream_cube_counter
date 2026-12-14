# 1 Introduction

Hololive Dreams (HoloDori) is a rhythm and role-playing game developed by Hololive Production with 54 playable characters, and it passed 3 million downloads in September 2026. Alongside its rhythm gameplay it runs character progression systems, one of which, the Holomem Board, is upgraded by investing cubes on board nodes. Because a stronger board raises scores and leaderboard standing, and because limited-time events convert high scores into rewards that fund the game's gacha, allocating cubes efficiently has a direct payoff for players.

> **[Figure 1 placeholder: to be supplied by the author.]** A Holomem Board screenshot showing cubes already placed on individual board nodes, which motivates reading the full board state rather than only per-type totals.

*Figure 1. A Holomem Board as the game presents it, with cubes already invested on individual nodes. The screenshot shows why a count per gem type is only an intermediate step toward recovering which nodes hold which cubes.*

To assist players with character optimization, third-party tools such as holodori.best plan character builds from a player's current progression, but they rely on the player maintaining that information by hand. With 54 characters to check one board at a time, and multiple cube types per board, the upkeep is repetitive and prone to error, which is the barrier to using these tools effectively.

> **[Figure 2 placeholder: to be supplied by the author.]** A holodori.best screenshot showing its build-planning interface and the manual data-entry fields a player maintains, which illustrates the hand-keyed data problem described above.

*Figure 2. The build-planning view of a third-party optimization tool such as holodori.best, where a player must enter and keep current each character's build and resource data by hand.*

To address this problem, this project introduces Hololive Dreams Cube Counter, a screenshot-based cube accounting tool. Users supply screenshots of their Holomem Boards, optionally captured by a bundled macro, and the system uses computer vision to identify cubes by color and size and optical character recognition (OCR) to read their quantities, then sums each type and adds the totals entered from the player's inventory. The contribution is a self-calibrating, layout-invariant pipeline that measures its reference color and grid geometry from each image instead of assuming them.

The aim is quality of life, not a replacement for existing planners: by converting screenshots into per-type counts, it removes the manual gathering step and frees players to spend effort on the optimization decisions.

