import unittest

from campus_guide import (
    CAMPUS_GRAPH,
    START_NODE,
    answer_query,
    bfs_route,
    identify_service,
    tokenize,
)


class CampusGuideTests(unittest.TestCase):
    def test_normalization_and_tokenization(self):
        self.assertEqual(tokenize("  Library!!! and BOOKS  "), ["library", "and", "books"])

    def test_three_recognized_services(self):
        cases = [
            ("I need help with the library", "Library"),
            ("Where is the registration office?", "Registration"),
            ("I am hungry and need food", "Cafeteria"),
        ]
        for query, expected in cases:
            with self.subTest(query=query):
                self.assertIn(expected, answer_query(query))
                self.assertIn("Route:", answer_query(query))

    def test_medical_service_is_recognized(self):
        self.assertIn("Clinic", answer_query("I need to visit the medical clinic"))

    def test_unknown_query_has_fallback(self):
        result = answer_query("Where can I rent a bicycle?")
        self.assertIn("could not recognize", result)
        self.assertNotIn("Route:", result)

    def test_bfs_returns_valid_shortest_routes(self):
        for service in ("Library", "Registration", "Cafeteria", "Clinic"):
            route, trace = bfs_route(CAMPUS_GRAPH, START_NODE, service)
            self.assertIsNotNone(route)
            self.assertEqual(route[0], START_NODE)
            self.assertEqual(route[-1], service)
            self.assertIn(service, trace)
            for current, neighbor in zip(route, route[1:]):
                self.assertIn(neighbor, CAMPUS_GRAPH[current])

    def test_keyword_rules(self):
        self.assertEqual(identify_service(["books", "library"]), "Library")
        self.assertEqual(identify_service(["course", "registration"]), "Registration")
        self.assertEqual(identify_service(["random", "query"]), None)


if __name__ == "__main__":
    unittest.main()
