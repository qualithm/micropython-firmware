import json
import unittest


def read(path):
    with open(path) as f:
        return f.read()


class TestComponents(unittest.TestCase):
    def setUp(self):
        self.parts = json.loads(read("components.json"))["components"]

    def version(self, name):
        return next(part["version"] for part in self.parts if part["name"] == name)

    def test_lists_the_micropython_the_build_pins(self):
        pin = "MICROPYTHON_VERSION=" + self.version("MicroPython") + "\n"
        self.assertTrue(pin in read(".claude/checks/micropython-firmware.sh"))

    def test_lists_the_esp_idf_the_build_pins(self):
        pin = "espressif/idf:v" + self.version("ESP-IDF") + "@"
        self.assertTrue(pin in read(".claude/checks.json"))

    def test_the_notices_name_every_component(self):
        notices = read("THIRD_PARTY_NOTICES.txt")
        for part in self.parts:
            line = "{} {} ({})\n".format(part["name"], part["version"], part["licence"])
            self.assertTrue(line in notices, line)


if __name__ == "__main__":
    unittest.main()
