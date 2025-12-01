import winzy
from winzy_hotkeys.app import main
import pathlib


def create_parser(subparser):
    parser = subparser.add_parser("hotkeys", description="Hotkeys with winzy")
    # Add subprser arguments here.
    yamlfile = pathlib.Path().home() / "myhotkeys.yml"
    parser.add_argument(
        "-y",
        "--yaml-filename",
        default=yamlfile,
        type=str,
        help="Yaml file where hotkeys are stored. default : %(default)s",
    )
    return parser


class WinzyPlugin:
    """Hotkeys with winzy"""

    __name__ = "hotkeys"

    @winzy.hookimpl
    def register_commands(self, subparser):
        self.parser = create_parser(subparser)
        self.parser.set_defaults(func=self.run)

    def run(self, args):
        # add actual call here
        main(args)

    def hello(self, args):
        # this routine will be called when 'winzy hotkeys' is called.
        print("Hello! This is an example ``winzy`` plugin.")


hotkeys_plugin = WinzyPlugin()
