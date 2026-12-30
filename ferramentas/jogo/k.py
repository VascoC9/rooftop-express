import json
from playwright.sync_api import sync_playwright as P
exec(open('t_menu.py').read().split("    g=novo(393,852)\n")[0].replace("with P() as p:","p=P().start()\nif 1:"))
