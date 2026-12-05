#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Deterministic: the same fixed poem text is written on every run.
No network, no extra files, no input.
"""

import os

POEM = """Unsent, 2 a.m.

The phone lights the ceiling blue.
I typed it all - the sorry, the whole of it -
then watched the cursor blink, patient as a pulse.

I was going to say the door. The way it closed.
The kitchen still keeps your mug where you left it,
rinsed and waiting for a morning that never came back.

I never wrote the worst of it: that I still pull up
your street on the map, as if the blue dot knows
a way back to the version of us that stayed.

Delete, delete. The words fold home, one by one,
like birds called back too late to the wire.
The screen goes dark. My thumb hovers, still warm,
still reaching for a name that isn't mine to send to anymore.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
