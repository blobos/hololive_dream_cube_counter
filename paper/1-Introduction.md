# 1 Introduction

Hololive Dreams (HoloDori) is a rhythm and role-playing game developed by Hololive Production with 54 playable characters, and it passed 3 million downloads in September 2026. Alongside its rhythm gameplay it runs character progression systems, one of which, the Holomem Board, is upgraded by investing cubes on board nodes. Because a stronger board raises scores and leaderboard standing, and because limited-time events convert high scores into rewards that fund the game's gacha, allocating cubes efficiently has a direct payoff for players. Figure 1 shows one such board.

![A Holomem Board on a pale pink grid, its round node icons arranged in clusters, most already holding an upgrade icon](figures/fig01-holomem-board.png)

*Figure 1. A Holomem Board as the game presents it, with cubes already invested on individual nodes. The screenshot shows why a count per cube label is only an intermediate step toward recovering which nodes hold which cubes.*

To assist players with character optimization, third-party tools such as holodori.best plan character builds from a player's current progression, but they rely on the player maintaining that information by hand. With 54 characters to check one board at a time, and multiple cube labels per board, the upkeep is repetitive and prone to error, which is the barrier to using these tools effectively, as Figure 2 shows.

![A holodori.best form headed Input the materials you own, with a two-by-four grid of numeric boxes each beside a cube icon, and option checkboxes below](figures/fig02-holodori-best-input.png)

*Figure 2. The build-planning view of a third-party optimization tool such as holodori.best, where a player must enter and keep current each character's build and resource data by hand.*

To address this problem, this project introduces Hololive Dreams Cube Counter, a screenshot-based cube accounting tool. Users supply screenshots of their Holomem Boards, optionally captured by a bundled macro, and the system uses computer vision to identify cubes by color and size and optical character recognition (OCR) to read their quantities, then sums by label and adds the totals entered from the player's inventory. The contribution is a self-calibrating, layout-invariant pipeline that measures its reference color and grid geometry from each image instead of assuming them.

The aim is quality of life, not a replacement for existing planners: by converting screenshots into per-label counts, it removes the manual gathering step and frees players to spend effort on the optimization decisions.

