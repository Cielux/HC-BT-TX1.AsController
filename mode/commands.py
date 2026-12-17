import json
from os import system
from pathlib import Path

import pynput.mouse
from pynput.keyboard import Controller, Key

from mode.base_mode import Mode

keyboard = Controller()
mouse = pynput.mouse.Controller()


class Commands(Mode):
    def __init__(self, config_dir: Path):
        self.config_path = config_dir / "config.json"
        self._reload_config()

    def pwsh_run(self, fin_command: str) -> bool:
        exit_code = system(f'powershell -Command "{fin_command}"')
        return exit_code == 0

    def execute(self, command: str) -> bool:
        if len(command) <= 3:
            return bool(self._reserved(command))
        else:
            fin_command = self.config.get(command)
            if fin_command:
                return self.pwsh_run(fin_command)
            else:
                return False

    def _reload_config(self):
        self.config = {}
        try:
            with open(self.config_path, "r") as config_file:
                self.config: dict = json.load(config_file)
        except FileNotFoundError:
            with open(self.config_path, "w") as config_file:
                json.dump({}, config_file)
            print("cwd/config.json不存在。已创建空json")
        except json.JSONDecodeError:
            print("json格式错误")
            self.config = {}
        if not isinstance(self.config, dict):
            print("config.json格式错误")
            self.config = {}

    def _reserved(self, command: str) -> bool:
        match command:
            # special operations
            case "0":
                with keyboard.pressed(Key.alt):
                    keyboard.press(Key.f4)
                    keyboard.release(Key.f4)
            case "1":
                with keyboard.pressed(Key.cmd):
                    keyboard.press("d")
                    keyboard.release("d")
            case "00":
                keyboard.press(Key.down)
                keyboard.release(Key.down)
            case "01":
                keyboard.press(Key.right)
                keyboard.release(Key.right)
            case "10":
                keyboard.press(Key.left)
                keyboard.release(Key.left)
            case "11":
                keyboard.press(Key.up)
                keyboard.release(Key.up)
            case "000":
                keyboard.press(Key.enter)
                keyboard.release(Key.enter)
            case "001":
                keyboard.press(Key.esc)
                keyboard.release(Key.esc)
            case "010":
                mouse.scroll(0, 2)
            case "100":
                with keyboard.pressed(Key.cmd):
                    keyboard.press(Key.up)
                    keyboard.release(Key.up)
            case "011":
                ...
            case "110":
                self._reload_config()
            case "101":
                mouse.scroll(0, -2)
            case "111":
                system("start https://github.com/Cielux")
            case _:
                return False
        return True
