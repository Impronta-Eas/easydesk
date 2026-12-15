import unittest
from pathlib import Path
from scripts.security_gate import validate_compose

ROOT = Path(__file__).resolve().parents[1]
BASE = (ROOT / "deploy/compose.lab.yml").read_text(encoding="utf-8")


class SecurityGateTests(unittest.TestCase):
    def test_baseline_passes(self):
        self.assertEqual(validate_compose(BASE), [])

    def test_rejects_public_port(self):
        self.assertTrue(validate_compose(BASE.replace("127.0.0.1:8443:443", "0.0.0.0:8443:443")))

    def test_rejects_floating_image(self):
        self.assertTrue(validate_compose(BASE.replace("1.3.2-slim-debian", "latest")))

    def test_rejects_new_public_accounts(self):
        self.assertTrue(validate_compose(BASE.replace("ALLOW_NEW_ACCOUNTS: 'false'", "ALLOW_NEW_ACCOUNTS: 'true'")))

    def test_rejects_plugin_enablement(self):
        self.assertTrue(validate_compose(BASE.replace("ALLOW_PLUGINS: 'false'", "ALLOW_PLUGINS: 'true'")))

    def test_rejects_privileged_container(self):
        self.assertTrue(validate_compose(BASE.replace("restart: 'no'", "privileged: true\n    restart: 'no'")))

    def test_rejects_additional_exposed_port(self):
        self.assertTrue(validate_compose(BASE.replace("- '127.0.0.1:8443:443'", "- '127.0.0.1:8443:443'\n      - '8080:80'")))

    def test_rejects_non_lab_profile(self):
        self.assertTrue(validate_compose(BASE.replace("profiles: [lab]", "profiles: [prod]")))


    def test_rejects_quoted_privileged_container(self):
        unsafe = BASE.replace("restart: 'no'", "privileged: 'true'\n    restart: 'no'")
        self.assertTrue(validate_compose(unsafe))

    def test_rejects_extra_ipv6_port_mapping(self):
        unsafe = BASE.replace(
            "- '127.0.0.1:8443:443'",
            "- '127.0.0.1:8443:443'\n      - '[::]:9443:443'",
        )
        self.assertTrue(validate_compose(unsafe))

    def test_rejects_extra_long_syntax_port_mapping(self):
        unsafe = BASE.replace(
            "- '127.0.0.1:8443:443'",
            "- '127.0.0.1:8443:443'\n      - target: 443\n        published: '9443'\n        host_ip: 0.0.0.0",
        )
        self.assertTrue(validate_compose(unsafe))

    def test_rejects_quoted_host_network_mode(self):
        unsafe = BASE.replace("restart: 'no'", "network_mode: 'host'\n    restart: 'no'")
        self.assertTrue(validate_compose(unsafe))


if __name__ == "__main__":
    unittest.main()
