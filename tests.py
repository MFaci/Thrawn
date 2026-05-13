import unittest
from monitor import Firewall, Servidor

class TestMonitoramento(unittest.TestCase):
    def test_instanciacao(self):
        f = Firewall("FW-1")
        self.assertIsInstance(f, Firewall)

    def test_sobrescrita_metodo(self):
        s = Servidor("Srv-1")
        resultado = s.analisar_status()
        self.assertIn("CPU", resultado["status"])

if __name__ == '__main__':
    unittest.main()