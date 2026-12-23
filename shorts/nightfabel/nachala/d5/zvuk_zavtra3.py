"""Звук «Завтра» с причиной ухода: те же команды, что у zvuk_zavtra2.py, но фразы из konec2.json."""
import os, runpy

os.environ["KONEC"] = "konec2.json"
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "zvuk_zavtra2.py"), run_name="__main__")
