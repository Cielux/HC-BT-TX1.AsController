from pathlib import Path
from time import time

import keyboard

from mode.commands import Commands


class Controller:
    def __init__(self):
        self.commands = Commands(Path(__file__).parent)
        self.recording = False
        self.reset()

    def run(self):
        keyboard.hook_key("page down", self.on_pagedown_event, True)
        keyboard.hook_key("page up", self.on_pageup_event, True)
        keyboard.wait("end")

    def reset(self):
        self.input = ""
        self.start_time = 0

    def on_pagedown_event(self, event: keyboard.KeyboardEvent):
        if event.event_type != "up":
            return
        if self.recording:
            if self.commands.execute(self.input):
                print(f"execute {self.input} success")
            else:
                print(f"execute {self.input} failed, ignored")
            self.reset()
        self.recording = not self.recording
        print("=======")

    def on_pageup_event(self, event: keyboard.KeyboardEvent):
        if event.event_type != "up" or not self.recording:
            return
        if self.start_time == 0:
            self.start_time = time()
            print("o-", end="", flush=True)
        else:
            self.input += "0" if time() - self.start_time <= 0.4 else "1"
            self.start_time = 0
            print("-o")
        return


if __name__ == "__main__":
    controller = Controller()
    controller.run()
