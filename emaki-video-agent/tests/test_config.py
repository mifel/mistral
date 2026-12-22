import unittest

from main import EMAKI_AUTH_ENV_VAR, EMAKI_MCP_URL, agent


class AgentConfigTest(unittest.TestCase):
    def test_agent_name(self):
        self.assertEqual(agent.name, "emaki-video-agent")

    def test_emaki_mcp_url(self):
        self.assertEqual(EMAKI_MCP_URL, "https://emaki-mcp.emaki.deno.net/mcp")

    def test_auth_header_env_var(self):
        self.assertEqual(EMAKI_AUTH_ENV_VAR, "EMAKI_AUTH_HEADER")

    def test_duration_limit_is_enforced_in_instructions(self):
        self.assertIn("entre 4 y 30 segundos", agent.instructions)
        self.assertIn("nunca superes 30 segundos", agent.instructions)

    def test_final_url_is_required(self):
        self.assertIn("devuelve su URL", agent.instructions)
        self.assertIn("No inventes URLs", agent.instructions)


if __name__ == "__main__":
    unittest.main()
