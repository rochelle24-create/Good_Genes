# 🧬 Good Genes

**A personal DNA trait dashboard: strengths, lucky health wins and fun quirks, shown as glowing neon cards.**

**Live app: [goodgenes.streamlit.app](https://goodgenes.streamlit.app/)**

## About the project

Good Genes is a personal project that turns my own DNA results into a deck of collectible trait cards. Instead of a long, clinical report, it shows the bright side of my genome: the strengths I inherited, a few good-news health findings, and the harmless quirks that make great trivia, like how I smell flowers or taste bitter coffee.

The results come from a real **Promethease** report built from my own raw DNA data. Promethease matches a person's DNA to the research collected on **SNPedia**, the open wiki of human genetic variants. Each card here is one of those real findings.

## How the results were chosen

- **Only good or harmless results.** I tried to use only positive genetic results: Promethease entries marked "Good", plus fun, harmless traits from the unrated ones. Negative or "Bad" results were left out on purpose.
- **Health wins only.** Health cards appear only when the finding is good news, such as a lower risk or a link to longevity.
- **Hand-picked.** I chose every card myself and sorted them into groups like Fitness & Muscle, Mind & Personality, Health & Longevity, Taste & Smell and Looks.

## Privacy: the ID, never the letters

Every card shows the variant's **rsID** (for example, rs1815739), so anyone can look up the research behind it. It **never shows my actual genotype letters**, like (T;T) or (A;G).

The dashboard was built offline on my own computer. My raw DNA file and Promethease report were never uploaded anywhere, and this repository contains no DNA data at all. As a safety net, the app refuses to show any page that contains genotype letters.

## How to use it

- Switch between the **Good Genes** and **Fun Traits** tabs.
- Swipe or use the arrows to move through each group of cards.
- **Click a card to flip it over.** The back shows more about the trait: the gene, the rsID, the Promethease magnitude (how notable the finding is), and a **link to its SNPedia page** with the full story.

## What's in this repo

| File | What it does |
|---|---|
| `app.py` | The Streamlit app that shows the dashboard |
| `good-genes.html` | The finished dashboard with my chosen cards |
| `requirements.txt` | Tells Streamlit what to install |
| `.streamlit/config.toml` | Black theme for the page |
| `.gitignore` | Blocks DNA data files from ever being added |

## Good to know

This project is for fun and curiosity, not health advice. A single genetic variant only nudges a trait or a risk; it doesn't decide it. Many findings come from single studies and may not hold up in later research.

Built with Python and Streamlit. Data from Promethease and SNPedia.
