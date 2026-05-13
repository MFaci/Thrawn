from abc import ABC, abstractmethod
import random

# Classe Abstrata
class Dispositivo(ABC):
    """Classe base para todos os ativos da rede."""
    def __init__(self, nome: str):
        self.nome = nome

    @abstractmethod
    def analisar_status(self) -> dict:
        """Método abstrato que obriga subclasses a implementarem lógica."""
        pass

# Herança e Sobrescrita
class Firewall(Dispositivo):
    def analisar_status(self):
        # Sobrescrita do método abstrato
        risco = random.choice(["Normal", "Ataque", "Alerta"])
        return {"nome": self.nome, "tipo": "Firewall", "status": risco}

class Servidor(Dispositivo):
    def analisar_status(self):
        uso = random.randint(5, 95)
        return {"nome": self.nome, "tipo": "Servidor", "status": f"{uso}% CPU"}

# Factory
class DispositivoFactory:
    @staticmethod
    def criar_dispositivo(tipo, nome):
        if tipo == "firewall": return Firewall(nome)
        if tipo == "servidor": return Servidor(nome)
        raise ValueError("Tipo desconhecido")