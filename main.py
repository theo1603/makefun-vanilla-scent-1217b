import os

TEXT = """Velvet Vanilla-Espresso Simmer

Need: 750ml water; 18g whole coffee beans, crushed; 1 vanilla pod, split, seeds scraped; 12g demerara sugar; 2 tsp jasmine rice; 5g cocoa powder; 5cm orange-peel strip, no pith; 1 cracked cardamom pod; 1/8 tsp salt.

1. Dry-toast coffee, rice and cardamom 60-90 seconds, shaking, until nutty; cool 2 minutes. Toasted rice bridges the leads, softening coffee so vanilla stays equal.
2. Put everything, vanilla seeds+pod, in a small pan. Heat to steaming, never boiling (85C); hold on lowest heat 45-60 minutes, topping to 750ml. Rest 10 minutes off heat.

Scent: orange-cardamom sparkle, then creamy vanilla and caramelised sugar over roasted coffee and cocoa, like affogato in a hotel lounge. Room only: never drink, put on skin, or leave unattended.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
