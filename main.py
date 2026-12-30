import os

TEXT = """My shop's called Buttons & Broth. I sell soup by the mug and fix coats while you eat.

The poster in the window says: BRING US THE COAT WITH THE MISSING BUTTON. WE'LL FEED YOU TILL IT'S BACK ON.

Under that there's a photo of my grandad's green coat, one button gone, steam coming off a bowl next to it. That's the whole window, really: the coat on a stand, a chipped blue enamel mug, three spools of thread, and a handwritten list of today's soups. Tomato lentil. Chicken and sweetcorn. Potato leek if you're skint.

I've hired Mrs. Adeyemi from two doors down. She's 71, she can sew a button on in four minutes, and she tells everyone if their coat needs more than a button. No upselling. She hates that.

It's £6.50 for soup, bread, and one button sewn back on. Promise: if the button falls off again within 30 days, we fix it free and your next mug's on us.

Call 07700 900123, say code BUTTON6, and we'll put the kettle on."""


def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {path}")


if __name__ == "__main__":
    main()
