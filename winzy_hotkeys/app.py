import keyboard
import yaml
import sys
import os
from dataclasses import dataclass, field


@dataclass
class AbbreviationManager:
    """Manages the registration and reloading of keyboard abbreviations."""

    hotkey_reload: str = "control+space+shift"
    yaml_filename: str = "myhotkeys.yml"
    default_data: dict = field(
        default_factory=lambda: {
            "omw": "on my way",
            "brb": "be right back",
            "nm": "not much",
        }
    )

    abbreviations: dict = field(default_factory=dict)
    abbreviation_ids: dict = field(default_factory=dict)

    def __post_init__(self):
        """Initializes the manager by loading data and registering hotkeys."""
        self.abbreviations = self.default_data.copy()
        self.load_and_register()

        print(f"Registered reload hotkey: {self.hotkey_reload}")
        keyboard.add_hotkey(self.hotkey_reload, self.reload_abbreviations)

    def read_yaml(self) -> dict:
        """Reads and safely loads abbreviations from the YAML file."""
        if not os.path.exists(self.yaml_filename):
            print(f"YAML file not found: {self.yaml_filename}", file=sys.stderr)
            return {}

        try:
            with open(self.yaml_filename, "r") as f:
                return yaml.safe_load(f) or {}
        except yaml.YAMLError as exc:
            print(f"Error parsing YAML file: {exc}", file=sys.stderr)
            return {}
        except Exception as exc:
            print(f"An unexpected error occurred: {exc}", file=sys.stderr)
            return {}

    def register_abbreviations(self):
        """Registers all abbreviations and stores their hook IDs."""
        for key, val in self.abbreviations.items():
            hook_id = keyboard.add_abbreviation(key, val)
            self.abbreviation_ids[key] = hook_id
            print(f"Registered: {key}")

    def unregister_all_abbreviations(self):
        """Removes all currently active abbreviations using their stored IDs."""
        for key, hook_id in list(self.abbreviation_ids.items()):
            keyboard.remove_abbreviation(hook_id)
            del self.abbreviation_ids[key]

    def load_and_register(self):
        """Loads data from the YAML file and registers all abbreviations."""
        yaml_data = self.read_yaml()
        self.abbreviations.update(yaml_data)
        self.register_abbreviations()

    def reload_abbreviations(self):
        """Callback function for the reload hotkey."""
        print("Reloading abbreviations...")

        # Unregister hotkey first so it is not removed
        keyboard.unhook_key(self.hotkey_reload)
        keyboard.unhook_all_hotkeys()

        # Remove all current abbreviations
        self.unregister_all_abbreviations()

        # Reload defaults + YAML
        self.abbreviations = self.default_data.copy()
        self.load_and_register()

        # Re-add the reload hotkey
        keyboard.add_hotkey(self.hotkey_reload, self.reload_abbreviations)

        print("Abbreviations reloaded successfully!")


def main(args):
    if args is None:
        manager = AbbreviationManager()
    else:
        yaml_filename = args.yaml_filename
        manager = AbbreviationManager(yaml_filename=yaml_filename)

    print("Script is running. Press Ctrl+Space+Shift to reload or exit with Ctrl+C.")
    try:
        keyboard.wait()
    except KeyboardInterrupt:
        print("\nExiting script.")
        sys.exit(0)


if __name__ == "__main__":
    main(None)
