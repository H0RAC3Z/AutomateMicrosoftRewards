import os
import random
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SEARCHES = 60

SEARCH_PARTS = [
    ["what", "why", "when", "how", "where"],
    ["is", "are", "might", "never", "would", "should", "could", "cant", "didnt"],
    [
        "dogs", "cats", "rats", "horses", "birds", "fish", "hamsters",
        "snakes", "lizards", "frogs", "insects", "bees", "ants", "donuts",
        "pizza", "bread", "chocolate", "cheese", "milk", "coffee", "energy drinks",
        "protein bars", "laptops", "phones", "tablets", "computers", "desktops",
        "servers", "routers", "modems", "switches", "keyboards", "mice", "monitors",
        "printers", "batteries", "chargers", "power supplies", "extension cords",
        "generators", "engines", "motors", "fans", "cars", "electric vehicles",
        "trucks", "bikes", "drones", "robots", "machines", "apps", "programs",
        "scripts", "algorithms", "ai systems", "models", "databases", "servers",
        "cloud services", "websites", "browsers", "operating systems", "updates",
        "drivers", "plugins", "extensions", "networks", "connections", "signals",
        "packets", "requests", "responses", "sessions", "people", "kids", "students",
        "employees", "managers", "drivers", "teams", "users", "customers", "arguments",
        "conversations", "meetings", "projects", "plans", "systems", "processes",
        "workflows",
    ],
    [
        "explode", "overheat", "crash", "freeze", "fail", "break", "stop working",
        "malfunction", "restart randomly", "shut down unexpectedly", "run slowly",
        "run fast", "slow down", "speed up", "lag", "stutter", "timeout",
        "consume too much power", "drain batteries", "lose charge", "heat up", "overload",
        "lose data", "corrupt data", "cause errors", "produce warnings", "throw exceptions",
        "fail silently", "behave strangely", "act unpredictably", "disconnect", "lose signal",
        "drop connections", "fail to connect", "block traffic", "spin", "jump", "vibrate",
        "shake", "move randomly", "fall over", "argue", "panic", "complain", "make mistakes",
        "ignore warnings", "miss deadlines", "cause problems", "work intermittently",
        "stop responding", "perform poorly", "work as expected",
    ],
]

def get_data_dir() -> Path:
    """Return a platform-appropriate directory for the isolated Edge profile."""
    if os.name == "nt":
        config_root = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    else:
        config_root = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return config_root / "microsoft-edge-rewards-automation"


SELENIUM_DATA_DIR = get_data_dir()


def prepare_profile() -> Path:
    """Return the isolated Edge data-directory used by the automation."""
    SELENIUM_DATA_DIR.mkdir(parents=True, exist_ok=True)
    return SELENIUM_DATA_DIR


def make_search() -> str:
    return " ".join(random.choice(part) for part in SEARCH_PARTS)


def main() -> None:
    options = Options()
    options.add_argument(f"--user-data-dir={prepare_profile()}")

    driver = webdriver.Edge(options=options)
    try:
        driver.get("https://www.bing.com/")
        wait = WebDriverWait(driver, 10)
        for _ in range(SEARCHES):
            search_box = wait.until(EC.element_to_be_clickable((By.NAME, "q")))
            search_box.clear()
            for character in make_search():
                search_box.send_keys(character)
                time.sleep(random.uniform(0.05, 0.15))
            search_box.send_keys(Keys.ENTER)
            time.sleep(5)
    finally:
        driver.quit()

        
if __name__ == "__main__":
    main()
