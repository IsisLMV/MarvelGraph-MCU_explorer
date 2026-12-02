"""Testes básicos sem instalar pytest: python -m unittest discover -s tests -v"""
from pathlib import Path
import sys
import unittest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from main import carregar_json, validar_base
from grafo import criar_grafo_conhecimento, criar_subgrafo_cronologico
from operacoes import adicionar_no, remover_no, adicionar_relacionamento, remover_relacionamento
from consultas import buscar_nos
import networkx as nx


class TestesMarvelGraph(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.filmes, cls.personagens, cls.equipes, cls.joias, cls.relacoes = (
            carregar_json(f + ".json") for f in
            ("filmes", "personagens", "equipes", "joias", "relacionamentos")
        )
        validar_base(cls.filmes, cls.personagens, cls.equipes, cls.joias, cls.relacoes)
        cls.grafo = criar_grafo_conhecimento(cls.filmes, cls.personagens,
                                            cls.equipes, cls.joias, cls.relacoes)

    def test_nos_e_arestas(self):
        self.assertEqual(self.grafo.number_of_nodes(), 64)
        self.assertEqual(self.grafo.number_of_edges(), 188)
        self.assertTrue(self.grafo.is_directed())
        self.assertTrue(self.grafo.is_multigraph())

    def test_busca_tony(self):
        self.assertIn("personagem_tony_stark", buscar_nos(self.grafo, "tony"))

    def test_cronologia_sem_atalhos(self):
        cron = criar_subgrafo_cronologico(self.grafo)
        self.assertEqual(cron.number_of_nodes(), 23)
        self.assertEqual(cron.number_of_edges(), 22)
        caminho = nx.shortest_path(cron, "filme_homem_de_ferro", "filme_os_vingadores")
        self.assertEqual(len(caminho) - 1, 4)

    def test_crud_sem_alterar_base(self):
        copia = self.grafo.copy()
        adicionar_no(copia, "personagem_teste", "personagem", nome="Teste")
        adicionar_relacionamento(copia, "personagem_teste", "filme_homem_de_ferro", "aparece_em")
        self.assertEqual(copia.number_of_edges(), 189)
        remover_relacionamento(copia, "personagem_teste", "filme_homem_de_ferro", "aparece_em")
        remover_no(copia, "personagem_teste")
        self.assertEqual(copia.number_of_nodes(), 64)
        self.assertEqual(copia.number_of_edges(), 188)

    def test_grafo_fraco_conexo(self):
        self.assertTrue(nx.is_weakly_connected(self.grafo))
        self.assertFalse(nx.is_strongly_connected(self.grafo))


if __name__ == "__main__":
    unittest.main()
