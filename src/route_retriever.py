"""RAG Retriever: Fetch and parse route data."""

import os
import json
from pathlib import Path
from typing import Dict, List


class RouteRetriever:
    """Retrieves route data from /data/routes/ directory."""

    def __init__(self, routes_dir: str = "data/routes"):
        self.routes_dir = Path(routes_dir)
        self.routes_cache = {}

    def load_all_routes(self) -> Dict[str, Dict]:
        """Load all available routes."""
        routes = {}
        for route_file in self.routes_dir.glob("*.md"):
            route_name = route_file.stem  # filename without extension
            routes[route_name] = self._parse_route_file(route_file)
        return routes

    def get_route(self, route_id: str) -> Dict:
        """Retrieve a specific route by ID."""
        route_file = self.routes_dir / f"{route_id}.md"
        if not route_file.exists():
            raise FileNotFoundError(f"Route not found: {route_id}")
        return self._parse_route_file(route_file)

    def _parse_route_file(self, filepath: Path) -> Dict:
        """Parse markdown route file into structured data."""
        with open(filepath, 'r') as f:
            content = f.read()

        route_data = {
            "file": str(filepath),
            "content": content,
            "metadata": self._extract_metadata(content),
            "sections": self._extract_sections(content)
        }
        return route_data

    def _extract_metadata(self, content: str) -> Dict:
        """Extract key metadata from route file."""
        metadata = {}
        lines = content.split('\n')

        for line in lines:
            if 'Time of Day:' in line:
                value = line.split(':', 1)[1].strip().replace('**', '')
                metadata['time_of_day'] = value
            elif 'Distance:' in line:
                value = line.split(':', 1)[1].strip().replace('**', '').split()[0]
                try:
                    metadata['distance_km'] = float(value)
                except ValueError:
                    pass
            elif 'Terrain:' in line:
                value = line.split(':', 1)[1].strip().replace('**', '')
                metadata['terrain'] = value
            elif 'Setting:' in line:
                value = line.split(':', 1)[1].strip().replace('**', '')
                metadata['setting'] = value
            elif 'Difficulty:' in line:
                value = line.split(':', 1)[1].strip().replace('**', '')
                metadata['difficulty'] = value

        return metadata

    def _extract_sections(self, content: str) -> List[Dict]:
        """Extract route sections and their music needs."""
        sections = []
        in_table = False
        lines = content.split('\n')

        for i, line in enumerate(lines):
            if '| Section | Distance' in line:
                in_table = True
                continue
            if in_table and line.strip().startswith('|') and '---' not in line:
                parts = [p.strip() for p in line.split('|')[1:-1]]
                if len(parts) >= 5:
                    section = {
                        'name': parts[0],
                        'distance': parts[1],
                        'terrain': parts[2],
                        'characteristics': parts[3],
                        'music_needs': parts[4]
                    }
                    sections.append(section)
            elif in_table and '|' not in line:
                in_table = False

        return sections


def retrieve_route(route_id: str) -> Dict:
    """Convenience function to retrieve a route."""
    retriever = RouteRetriever()
    return retriever.get_route(route_id)


if __name__ == "__main__":
    retriever = RouteRetriever()
    routes = retriever.load_all_routes()
    print(f"Available routes: {list(routes.keys())}")

    if routes:
        first_route = list(routes.values())[0]
        print(f"\nMetadata: {first_route['metadata']}")
        print(f"Sections: {first_route['sections'][:2]}")  # Show first 2 sections