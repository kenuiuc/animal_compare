#!/usr/bin/env python3
"""
Dynamic Species Input Handler
Handles user input for any two animal species and resolves taxonomic information
"""
import json
import requests
import re
from typing import Dict, List, Tuple, Optional

class SpeciesResolver:
    """Resolves animal names to scientific names and taxonomic information"""

    def __init__(self):
        self.species_cache = {}
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'SpeciesResolver/1.0 (Educational Research)'
        })

    def resolve_species(self, animal_name: str) -> Dict:
        """
        Resolve an animal name to scientific classification

        Args:
            animal_name: Common or scientific name of animal

        Returns:
            Dict with taxonomic information
        """
        print(f"🔍 Resolving taxonomic information for '{animal_name}'...")

        if animal_name.lower() in self.species_cache:
            return self.species_cache[animal_name.lower()]

        # Try multiple strategies to find the species
        result = (
            self._try_wikidata_search(animal_name) or
            self._try_wikipedia_api_search(animal_name) or
            self._try_common_species_lookup(animal_name) or
            self._create_fallback_entry(animal_name)
        )

        self.species_cache[animal_name.lower()] = result
        return result

    def _try_wikidata_search(self, animal_name: str) -> Optional[Dict]:
        """Try to find species info using Wikidata"""
        try:
            # Search Wikidata for the animal
            search_url = "https://www.wikidata.org/w/api.php"
            search_params = {
                'action': 'wbsearchentities',
                'format': 'json',
                'language': 'en',
                'type': 'item',
                'search': animal_name
            }

            response = self.session.get(search_url, params=search_params, timeout=10)
            response.raise_for_status()
            search_data = response.json()

            # Look for biological species in results
            for item in search_data.get('search', []):
                if any(keyword in item.get('description', '').lower()
                      for keyword in ['species', 'animal', 'mammal', 'bird', 'reptile']):

                    # Get detailed info about this item
                    entity_id = item['id']
                    entity_url = f"https://www.wikidata.org/wiki/Special:EntityData/{entity_id}.json"

                    entity_response = self.session.get(entity_url, timeout=10)
                    entity_data = entity_response.json()

                    entity = entity_data.get('entities', {}).get(entity_id, {})
                    claims = entity.get('claims', {})

                    # Extract taxonomic information
                    result = {
                        'common_name': animal_name.title(),
                        'scientific_name': self._extract_scientific_name(entity),
                        'kingdom': self._extract_taxonomy_level(claims, 'P171', 'Animalia'),  # kingdom
                        'phylum': self._extract_taxonomy_level(claims, 'P171', 'Chordata'),   # phylum
                        'class': self._extract_taxonomy_level(claims, 'P171'),                # class
                        'order': self._extract_taxonomy_level(claims, 'P171'),                # order
                        'family': self._extract_taxonomy_level(claims, 'P171'),               # family
                        'genus': self._extract_genus_from_scientific_name(self._extract_scientific_name(entity) or ''),
                        'source': 'wikidata',
                        'wikidata_id': entity_id
                    }

                    if result['scientific_name']:
                        print(f"✅ Found via Wikidata: {result['scientific_name']}")
                        return result

        except Exception as e:
            print(f"⚠️ Wikidata search failed: {e}")

        return None

    def _try_wikipedia_api_search(self, animal_name: str) -> Optional[Dict]:
        """Try to find species info using Wikipedia API"""
        try:
            # Search Wikipedia for the animal
            search_url = "https://en.wikipedia.org/w/api.php"
            search_params = {
                'action': 'query',
                'format': 'json',
                'list': 'search',
                'srsearch': f'"{animal_name}" species animal',
                'srlimit': 5
            }

            response = self.session.get(search_url, params=search_params, timeout=10)
            response.raise_for_status()
            data = response.json()

            for result in data.get('query', {}).get('search', []):
                title = result['title']

                # Get page content to extract taxonomic info
                content_params = {
                    'action': 'query',
                    'format': 'json',
                    'titles': title,
                    'prop': 'extracts',
                    'exintro': True,
                    'explaintext': True
                }

                content_response = self.session.get(search_url, params=content_params, timeout=10)
                content_data = content_response.json()

                pages = content_data.get('query', {}).get('pages', {})
                for page_id, page in pages.items():
                    extract = page.get('extract', '')

                    # Try to extract scientific name from the text
                    scientific_name = self._extract_scientific_name_from_text(extract)

                    if scientific_name:
                        result = {
                            'common_name': animal_name.title(),
                            'scientific_name': scientific_name,
                            'kingdom': 'Animalia',
                            'phylum': self._guess_phylum_from_text(extract),
                            'class': self._guess_class_from_text(extract),
                            'order': self._guess_order_from_text(extract),
                            'family': self._guess_family_from_text(extract),
                            'genus': self._extract_genus_from_scientific_name(scientific_name),
                            'source': 'wikipedia',
                            'wikipedia_title': title
                        }

                        print(f"✅ Found via Wikipedia: {scientific_name}")
                        return result

        except Exception as e:
            print(f"⚠️ Wikipedia search failed: {e}")

        return None

    def _try_common_species_lookup(self, animal_name: str) -> Optional[Dict]:
        """Fallback to common species database"""
        # Common animals database for fallback
        common_species = {
            'lion': {
                'scientific_name': 'Panthera leo',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Mammalia',
                'order': 'Carnivora',
                'family': 'Felidae',
                'genus': 'Panthera'
            },
            'tiger': {
                'scientific_name': 'Panthera tigris',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Mammalia',
                'order': 'Carnivora',
                'family': 'Felidae',
                'genus': 'Panthera'
            },
            'elephant': {
                'scientific_name': 'Loxodonta africana',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Mammalia',
                'order': 'Proboscidea',
                'family': 'Elephantidae',
                'genus': 'Loxodonta'
            },
            'bear': {
                'scientific_name': 'Ursus americanus',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Mammalia',
                'order': 'Carnivora',
                'family': 'Ursidae',
                'genus': 'Ursus'
            },
            'eagle': {
                'scientific_name': 'Aquila chrysaetos',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Aves',
                'order': 'Accipitriformes',
                'family': 'Accipitridae',
                'genus': 'Aquila'
            },
            'shark': {
                'scientific_name': 'Carcharodon carcharias',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Chondrichthyes',
                'order': 'Lamniformes',
                'family': 'Lamnidae',
                'genus': 'Carcharodon'
            },
            'dolphin': {
                'scientific_name': 'Tursiops truncatus',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Mammalia',
                'order': 'Artiodactyla',
                'family': 'Delphinidae',
                'genus': 'Tursiops'
            },
            'penguin': {
                'scientific_name': 'Spheniscus humboldti',
                'kingdom': 'Animalia',
                'phylum': 'Chordata',
                'class': 'Aves',
                'order': 'Sphenisciformes',
                'family': 'Spheniscidae',
                'genus': 'Spheniscus'
            }
        }

        animal_lower = animal_name.lower()

        # Direct match
        if animal_lower in common_species:
            result = common_species[animal_lower].copy()
            result['common_name'] = animal_name.title()
            result['source'] = 'common_database'
            print(f"✅ Found in common database: {result['scientific_name']}")
            return result

        # Partial match
        for key, data in common_species.items():
            if animal_lower in key or key in animal_lower:
                result = data.copy()
                result['common_name'] = animal_name.title()
                result['source'] = 'common_database'
                print(f"✅ Partial match in database: {result['scientific_name']}")
                return result

        return None

    def _create_fallback_entry(self, animal_name: str) -> Dict:
        """Create a fallback entry for unknown animals"""
        print(f"⚠️ Could not resolve '{animal_name}' - creating fallback entry")

        return {
            'common_name': animal_name.title(),
            'scientific_name': f'Species {animal_name.lower()}',
            'kingdom': 'Animalia',
            'phylum': 'Chordata',
            'class': 'Unknown',
            'order': 'Unknown',
            'family': 'Unknown',
            'genus': 'Unknown',
            'source': 'fallback',
            'note': 'Taxonomic information not found - using fallback values'
        }

    def _extract_scientific_name(self, entity: Dict) -> Optional[str]:
        """Extract scientific name from Wikidata entity"""
        # Look for scientific name in various places
        labels = entity.get('labels', {})
        if 'la' in labels:  # Latin label
            return labels['la']['value']

        # Look in claims for taxon name
        claims = entity.get('claims', {})
        if 'P225' in claims:  # taxon name property
            for claim in claims['P225']:
                if 'mainsnak' in claim and 'datavalue' in claim['mainsnak']:
                    return claim['mainsnak']['datavalue']['value']

        return None

    def _extract_scientific_name_from_text(self, text: str) -> Optional[str]:
        """Extract scientific name from Wikipedia text"""
        # Look for patterns like "Genus species"
        pattern = r'\b([A-Z][a-z]+\s+[a-z]+)\b'
        matches = re.findall(pattern, text)

        # Filter to likely scientific names (genus + species format)
        for match in matches:
            parts = match.split()
            if len(parts) == 2 and parts[0][0].isupper() and parts[1].islower():
                return match

        return None

    def _extract_genus_from_scientific_name(self, scientific_name: str) -> str:
        """Extract genus from scientific name"""
        if scientific_name and ' ' in scientific_name:
            return scientific_name.split()[0]
        return 'Unknown'

    def _extract_taxonomy_level(self, claims: Dict, property_id: str, target: Optional[str] = None) -> str:
        """Extract taxonomy level from Wikidata claims"""
        # This is a simplified implementation
        # In practice, would need to traverse the taxonomic hierarchy
        return 'Unknown'

    def _guess_phylum_from_text(self, text: str) -> str:
        """Guess phylum from text content"""
        text_lower = text.lower()
        if any(keyword in text_lower for keyword in ['vertebrate', 'backbone', 'mammal', 'bird', 'fish', 'reptile']):
            return 'Chordata'
        elif any(keyword in text_lower for keyword in ['insect', 'spider', 'crab', 'arthropod']):
            return 'Arthropoda'
        return 'Unknown'

    def _guess_class_from_text(self, text: str) -> str:
        """Guess class from text content"""
        text_lower = text.lower()
        if any(keyword in text_lower for keyword in ['mammal', 'fur', 'milk', 'warm-blooded']):
            return 'Mammalia'
        elif any(keyword in text_lower for keyword in ['bird', 'feather', 'flight', 'egg']):
            return 'Aves'
        elif any(keyword in text_lower for keyword in ['fish', 'gill', 'scale', 'aquatic']):
            return 'Actinopterygii'
        elif any(keyword in text_lower for keyword in ['reptile', 'scale', 'cold-blooded']):
            return 'Reptilia'
        return 'Unknown'

    def _guess_order_from_text(self, text: str) -> str:
        """Guess order from text content"""
        text_lower = text.lower()
        if any(keyword in text_lower for keyword in ['carnivore', 'predator', 'meat']):
            return 'Carnivora'
        elif any(keyword in text_lower for keyword in ['herbivore', 'plant', 'grazing']):
            return 'Artiodactyla'
        return 'Unknown'

    def _guess_family_from_text(self, text: str) -> str:
        """Guess family from text content"""
        text_lower = text.lower()
        if any(keyword in text_lower for keyword in ['cat', 'feline']):
            return 'Felidae'
        elif any(keyword in text_lower for keyword in ['dog', 'canine', 'wolf']):
            return 'Canidae'
        elif any(keyword in text_lower for keyword in ['bear']):
            return 'Ursidae'
        return 'Unknown'

def get_user_species_input() -> Tuple[str, str]:
    """Get two animal species from user input"""
    print("🐾 Dynamic Animal Species Comparison")
    print("=" * 40)
    print("Enter any two animals you'd like to compare!")
    print("Examples: lion, tiger, elephant, dolphin, eagle, shark")
    print()

    while True:
        animal1 = input("🦁 First animal: ").strip()
        if not animal1:
            print("⚠️ Please enter an animal name")
            continue

        animal2 = input("🐯 Second animal: ").strip()
        if not animal2:
            print("⚠️ Please enter an animal name")
            continue

        if animal1.lower() == animal2.lower():
            print("⚠️ Please enter two different animals")
            continue

        # Confirm selection
        print(f"\n📋 You selected: {animal1.title()} vs {animal2.title()}")
        confirm = input("Proceed with these animals? (y/n): ").strip().lower()

        if confirm in ['y', 'yes']:
            return animal1, animal2
        elif confirm in ['n', 'no']:
            print("Let's try again!\n")
            continue
        else:
            print("Please enter 'y' or 'n'\n")

def main():
    """Test the species resolver"""
    animal1, animal2 = get_user_species_input()

    resolver = SpeciesResolver()

    print(f"\n🔬 Resolving taxonomic information...")
    print("=" * 50)

    species1 = resolver.resolve_species(animal1)
    species2 = resolver.resolve_species(animal2)

    # Save to config file for other scripts to use
    config = {
        'species1': species1,
        'species2': species2,
        'comparison_name': f"{species1['common_name']} vs {species2['common_name']}"
    }

    with open('../output/reports/species_config.json', 'w') as f:
        json.dump(config, f, indent=2)

    print(f"\n✅ Species configuration saved!")
    print(f"📄 Config file: output/reports/species_config.json")

    return config

if __name__ == "__main__":
    main()
