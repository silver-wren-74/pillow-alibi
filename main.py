import os

# Revision vs judge order (unexpected punchline > distinct pillow voice >
# immediate clarity): owner acts (punches pillow into shape, whispers,
# drools), exact time 6:47, boss as social consequence, twist ending is an
# action -- the pillow reframes itself as the hostage sending regards.
LINE = (
    "At 6:47 you punched me flat, whispered 'five more minutes,' and "
    "drooled on me \u2014 tell your boss his hostage sends regards."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
