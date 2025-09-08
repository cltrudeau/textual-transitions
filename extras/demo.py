#!/usr/bin/env python
import asyncio

from textual.app import App, ComposeResult
from textual.containers import CenterMiddle, Container
from textual.widgets import Static, Label
from textual.worker import WorkerState

from textual_transitions import (Blinds, Curtain, Drapes, Fire, Iris, Matrix,
    Scanline, Water)

INSTRUCTIONS = """[#AAAAAA]Demos the transition effects found in this library. Each effect has a "before" and "after" state, with a call back which updates the contents of the display widget in between.

Press a letter to see an effect

[white]b[/] = blinds
[white]c[/] = curtain
[white]d[/] = drapes
[white]f[/] = fire
[white]i[/] = iris
[white]m[/] = matrix
[white]s[/] = scanline
[white]w[/] = water
"""

class DemoApp(App):
    CSS_PATH = "demo.tcss"

    def compose(self) -> ComposeResult:
        self.count = 0
        self.worker = None

        self.instructions = Static(INSTRUCTIONS, id="sidebar")
        yield self.instructions
        with CenterMiddle():
            with Container(id="effect_holder") as self.effect_holder:
                self.overlay = Container(id="overlay")
                yield self.overlay

                with Container(id="box_holder") as self.box_holder:
                    self.box = Static("foo", id="box")
                    yield self.box

    async def update_count(self):
        self.box.update(1000 * f"{self.count} ")
        self.count += 1

    async def on_mount(self):
        await self.update_count()

    async def run_effect(self, effect):
        self.overlay.mount(effect)
        self.worker = self.run_worker(effect.run(), exclusive=True)

    async def on_key(self, event):
        key = event.key
        if key in ["q", "Q"]:
            exit()

        if self.worker is not None and (self.worker.state !=
                WorkerState.SUCCESS):
            # Something is still running
            self.instructions.styles.background = "red"
            await asyncio.sleep(0.25)
            self.instructions.styles.background = None
            return

        if key in ["b", "B"]:
            effect = Blinds(self.effect_holder, num_blinds=5,
                callback=self.update_count, pad_left=1, pad_right=1,
                pad_top=1, pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["c", "C"]:
            effect = Curtain(self.effect_holder, callback=self.update_count,
                pad_left=1, pad_right=1, pad_top=1, pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["d", "D"]:
            effect = Drapes(self.effect_holder, callback=self.update_count,
                pad_left=1, pad_right=1, pad_top=1, pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["i", "I"]:
            effect = Iris(self.effect_holder, callback=self.update_count,
                pad_left=1, pad_right=1, pad_top=1, pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["f", "F"]:
            effect = Fire(self.effect_holder, callback=self.update_count,
                pad_left=1, pad_right=1, pad_top=1, pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["m", "M"]:
            effect = Matrix(self.effect_holder, seconds=2,
                callback=self.update_count, pad_left=1, pad_right=1, pad_top=1,
                pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["s", "S"]:
            effect = Scanline(self.effect_holder, thickness=4, seconds=4,
                callback=self.update_count, pad_left=1, pad_right=1, pad_top=1,
                pad_bottom=1)
            await self.run_effect(effect)
        elif key in ["w", "W"]:
            effect = Water(self.effect_holder, drip_time=3, flood_time=2,
                callback=self.update_count, pad_left=1, pad_right=1, pad_top=1,
                pad_bottom=1)
            await self.run_effect(effect)


if __name__ == "__main__":
    app = DemoApp()
    app.run()
