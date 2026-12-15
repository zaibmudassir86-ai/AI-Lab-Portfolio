"""Automated tests for the Lab 7 Campus Helpdesk Assistant."""
import unittest

from campus_helpdesk import (
    CAMPUS_GRAPH,
    answer_query,
    bfs_route,
    classify_query,
    clean_and_tokenize,
)


class CampusHelpdeskTests(unittest.TestCase):
    def test_text_cleaning_and_tokenization(self):
        self.assertEqual(
            clean_and_tokenize("Where can I get HELP with Registration?"),
            ["registration"],
        )

    def test_keyword_classification(self):
        tokens = clean_and_tokenize("How do I pay my semester fee voucher?")
        self.assertEqual(classify_query(tokens), "Accounts Office")

    def test_bfs_returns_shortest_route(self):
        route, trace = bfs_route(CAMPUS_GRAPH, "Helpdesk", "IT Department")
        self.assertEqual(
            route,
            ["Helpdesk", "Administration Office", "Examination Office", "IT Department"],
        )
        self.assertTrue(trace)

    def test_unknown_query_uses_safe_fallback(self):
        result = answer_query("Where is the swimming pool?")
        self.assertIsNone(result["service"])
        self.assertIsNone(result["route"])
        self.assertIn("could not identify", result["response"])

    def test_all_graph_edges_are_bidirectional(self):
        for location, neighbours in CAMPUS_GRAPH.items():
            for neighbour in neighbours:
                self.assertIn(location, CAMPUS_GRAPH[neighbour])


if __name__ == "__main__":
    unittest.main(verbosity=2)
