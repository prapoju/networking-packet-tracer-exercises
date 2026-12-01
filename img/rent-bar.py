# Draws the rent bar at the top of each level README: img/<level>/rent-bar.svg
# Run from the repo root: python3 img/rent-bar.py .
# Add each new level to "levels" with the money Jax has at its start and what its job pays.
import sys

root = sys.argv[1]
TARGET = 650
# level folder: (money at the start of the level, what the job pays or 0)
levels = {
    "00-nadias-whiteboard": (410, 0),
    "01-no-players-found": (410, 25),
    "02-cant-reach-the-back-office": (435, 40),
    "03-one-port-three-computers": (475, 45),
    "04-rachel-cant-see-the-x-rays": (520, 70),
}

W, H = 600, 96
X0, Y0, BW, BH = 20, 40, 560, 34

for level, (money, job) in levels.items():
    have = BW * money / TARGET
    extra = BW * job / TARGET
    job_part = ""
    if job:
        job_part = (f'<rect x="{X0 + have:.1f}" y="{Y0}" width="{extra:.1f}" height="{BH}" fill="#fee440"/>'
                    f'<text x="{X0 + have + extra + 8:.1f}" y="{Y0 + 23}" font-size="15" font-weight="bold" fill="#000">+{job} for this job</text>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Comic Sans MS, Comic Neue, Chalkboard SE, cursive" stroke-linejoin="round" stroke-linecap="round">
  <rect width="{W}" height="{H}" fill="#4cc9f0" stroke="#000" stroke-width="6"/>
  <text x="{X0}" y="28" font-size="18" font-weight="bold" fill="#000">RENT, DUE ON THE 1ST</text>
  <text x="{W - X0}" y="28" font-size="18" font-weight="bold" fill="#000" text-anchor="end">{money} / {TARGET}</text>
  <rect x="{X0}" y="{Y0}" width="{BW}" height="{BH}" fill="#fff"/>
  <rect x="{X0}" y="{Y0}" width="{have:.1f}" height="{BH}" fill="#38b000"/>
  {job_part}
  <rect x="{X0}" y="{Y0}" width="{BW}" height="{BH}" fill="none" stroke="#000" stroke-width="4"/>
  <line x1="{X0 + have:.1f}" y1="{Y0}" x2="{X0 + have:.1f}" y2="{Y0 + BH}" stroke="#000" stroke-width="3"/>
</svg>
'''
    open(f"{root}/img/{level}/rent-bar.svg", "w").write(svg)
