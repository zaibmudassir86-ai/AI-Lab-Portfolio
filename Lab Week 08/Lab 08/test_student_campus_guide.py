import unittest
from student_campus_guide import CAMPUS_GRAPH, answer_query, bfs_route, clean_and_tokenize, classify_query


class StudentCampusGuideTests(unittest.TestCase):
    def test_text_cleaning(self):
        self.assertEqual(clean_and_tokenize("Where is the LIBRARY?"), ["library"])

    def test_four_service_categories(self):
        self.assertEqual(classify_query(["library", "book"]), "Library")
        self.assertEqual(classify_query(["registration", "semester"]), "Registration Office")
        self.assertEqual(classify_query(["fee", "voucher"]), "Accounts Office")
        self.assertEqual(classify_query(["wifi", "portal"]), "IT Department")

    def test_bfs_shortest_path(self):
        path, trace = bfs_route(CAMPUS_GRAPH, "Helpdesk", "IT Department")
        self.assertEqual(path, ["Helpdesk", "Library", "IT Department"])
        self.assertTrue(trace)

    def test_unknown_query_fallback(self):
        result = answer_query("When is the swimming pool open?")
        self.assertIsNone(result["service"])
        self.assertIsNone(result["route"])
        self.assertIn("Helpdesk", result["response"])

    def test_ambiguous_query_fallback(self):
        result = answer_query("I need library fee information")
        self.assertIsNone(result["service"])

    def test_graph_connections_are_symmetric(self):
        for node, neighbours in CAMPUS_GRAPH.items():
            for neighbour in neighbours:
                self.assertIn(node, CAMPUS_GRAPH[neighbour])


if __name__ == "__main__":
    unittest.main(verbosity=2)
