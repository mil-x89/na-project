"""Thassos beaches used by the mockup.

NOTE: coordinates are APPROXIMATE. All except Trypiti come from the beach's
OpenStreetMap feature (natural=beach, © OpenStreetMap contributors, ODbL),
rounded to 4 decimals; Trypiti is not tagged in OSM and is hand-placed.
They are used to place map pins and to work out which way each beach faces.

The practical info (`Facilities`: parking, shade, sunbeds, beach bar, road,
crowds) is added in V2 after reviewer feedback. It is SIMULATED, based on
general descriptions of each beach, and should be checked before real use.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Facilities:
    """Practical info shown in the "Good to know" card (simulated, see module note)."""

    parking: str      # "easy" | "limited" | "none"
    shade: str        # "trees" | "some" | "none"
    sunbeds: bool     # sunbeds and umbrellas to rent
    beach_bar: bool   # beach bar / canteen on the beach
    road: str         # "paved" | "dirt"
    crowds: str       # "busy" | "moderate" | "quiet" (typical summer day)


@dataclass(frozen=True)
class Beach:
    id: str
    name: dict[str, str]          # {"en": ..., "el": ...}
    lat: float                    # approximate (see module note)
    lon: float                    # approximate (see module note)
    beach_type: str               # "sand" | "pebbles" | "mixed" | "marble"
    setting: str                  # "organized" | "quiet"
    description: dict[str, str]   # {"en": ..., "el": ...}
    facilities: Facilities


BEACHES: list[Beach] = [
    Beach(
        id="golden_beach",
        name={"en": "Golden Beach", "el": "Χρυσή Αμμουδιά"},
        lat=40.7306, lon=24.7610,
        beach_type="sand",
        setting="organized",
        description={
            "en": "A long bay of fine golden sand on the east coast, below Mount "
            "Ypsario. Shallow water, beach bars and tavernas.",
            "el": "Μεγάλος κόλπος με ψιλή χρυσή άμμο στην ανατολική ακτή, κάτω από "
            "το Υψάριο. Ρηχά νερά, beach bar και ταβέρνες.",
        },
        facilities=Facilities(parking="easy", shade="some", sunbeds=True, beach_bar=True, road="paved", crowds="busy"),
    ),
    Beach(
        id="paradise",
        name={"en": "Paradise Beach", "el": "Paradise"},
        lat=40.6452, lon=24.7671,
        beach_type="sand",
        setting="quiet",
        description={
            "en": "A pine-framed sandy cove in the south-east with turquoise water "
            "and a small islet offshore.",
            "el": "Αμμουδερός όρμος στα νοτιοανατολικά, με πεύκα, τιρκουάζ νερά "
            "και ένα νησάκι απέναντι.",
        },
        facilities=Facilities(parking="limited", shade="trees", sunbeds=False, beach_bar=True, road="paved", crowds="moderate"),
    ),
    Beach(
        id="aliki",
        name={"en": "Aliki", "el": "Αλυκή"},
        lat=40.6046, lon=24.7407,
        beach_type="mixed",
        setting="quiet",
        description={
            "en": "Two small bays on a peninsula with an ancient marble quarry and "
            "the ruins of an ancient settlement. Very clear water.",
            "el": "Δύο μικροί κόλποι σε χερσόνησο με αρχαίο λατομείο μαρμάρου και "
            "ερείπια αρχαίου οικισμού. Πολύ καθαρά νερά.",
        },
        facilities=Facilities(parking="limited", shade="some", sunbeds=False, beach_bar=True, road="paved", crowds="moderate"),
    ),
    Beach(
        id="saliara",
        name={"en": "Marble Beach (Saliara)", "el": "Σαλιάρα"},
        lat=40.7505, lon=24.7482,
        beach_type="marble",
        setting="organized",
        description={
            "en": "Bright white marble pebbles and dust from the nearby quarries "
            "make the water look intensely turquoise.",
            "el": "Λευκό μαρμάρινο βότσαλο και μαρμαρόσκονη από τα κοντινά λατομεία "
            "κάνουν το νερό έντονα τιρκουάζ.",
        },
        facilities=Facilities(parking="limited", shade="none", sunbeds=True, beach_bar=True, road="dirt", crowds="busy"),
    ),
    Beach(
        id="makryammos",
        name={"en": "Makryammos", "el": "Μακρύαμμος"},
        lat=40.7703, lon=24.7262,
        beach_type="sand",
        setting="organized",
        description={
            "en": "A sandy bay in a pine forest just east of Limenas, with full "
            "facilities.",
            "el": "Αμμουδερός κόλπος μέσα σε πευκοδάσος, λίγο ανατολικά του Λιμένα, "
            "με πλήρεις παροχές.",
        },
        facilities=Facilities(parking="easy", shade="trees", sunbeds=True, beach_bar=True, road="paved", crowds="busy"),
    ),
    Beach(
        id="psili_ammos",
        name={"en": "Psili Ammos", "el": "Ψιλή Άμμος"},
        lat=40.5840, lon=24.6307,
        beach_type="sand",
        setting="organized",
        description={
            "en": "As the name says, fine, soft sand. A popular, organized beach on "
            "the south coast, with shallow water.",
            "el": "Όπως λέει και το όνομά της, ψιλή, απαλή άμμος. Δημοφιλής "
            "οργανωμένη παραλία στη νότια ακτή, με ρηχά νερά.",
        },
        facilities=Facilities(parking="easy", shade="none", sunbeds=True, beach_bar=True, road="paved", crowds="busy"),
    ),
    Beach(
        id="glyfada",
        name={"en": "Glyfada", "el": "Γλυφάδα"},
        lat=40.7819, lon=24.6767,
        beach_type="mixed",
        setting="organized",
        description={
            "en": "A sheltered bay west of Limenas with sand and small pebbles, "
            "surrounded by pine trees.",
            "el": "Προστατευμένος κόλπος δυτικά του Λιμένα με άμμο και ψιλό "
            "βότσαλο, ανάμεσα σε πεύκα.",
        },
        facilities=Facilities(parking="easy", shade="trees", sunbeds=True, beach_bar=True, road="paved", crowds="moderate"),
    ),
    Beach(
        id="pachys",
        name={"en": "Pachys", "el": "Παχύς"},
        lat=40.7904, lon=24.6278,
        beach_type="sand",
        setting="quiet",
        description={
            "en": "A long sandy beach on the north-west coast, shaded by pines that "
            "reach almost to the water.",
            "el": "Μεγάλη αμμουδιά στη βορειοδυτική ακτή, με πεύκα που φτάνουν "
            "σχεδόν ως το νερό.",
        },
        facilities=Facilities(parking="easy", shade="trees", sunbeds=False, beach_bar=False, road="paved", crowds="quiet"),
    ),
    Beach(
        id="trypiti",
        name={"en": "Trypiti", "el": "Τρυπητή"},
        lat=40.5870, lon=24.6380,
        beach_type="sand",
        setting="organized",
        description={
            "en": "A wide sandy beach on the south coast with rock formations and "
            "sea caves at its edges.",
            "el": "Πλατιά αμμουδιά στη νότια ακτή με βραχώδεις σχηματισμούς και "
            "θαλάσσιες σπηλιές στις άκρες της.",
        },
        facilities=Facilities(parking="easy", shade="none", sunbeds=True, beach_bar=True, road="paved", crowds="busy"),
    ),
    Beach(
        id="livadi",
        name={"en": "Livadi", "el": "Λιβάδι"},
        lat=40.5979, lon=24.6921,
        beach_type="sand",
        setting="quiet",
        description={
            "en": "A quiet sandy cove in the south, reached by a dirt track, with "
            "clear and calm water.",
            "el": "Ήσυχος αμμουδερός όρμος στα νότια, με καθαρά, ήρεμα νερά. Η "
            "πρόσβαση γίνεται από χωματόδρομο.",
        },
        facilities=Facilities(parking="none", shade="some", sunbeds=False, beach_bar=False, road="dirt", crowds="quiet"),
    ),
]

BEACHES_BY_ID: dict[str, Beach] = {b.id: b for b in BEACHES}

# Most visited beaches, shown on the welcome screen (most popular first).
POPULAR: tuple[str, ...] = ("golden_beach", "saliara", "paradise", "makryammos", "aliki")


def get_beach(beach_id: str) -> Beach:
    return BEACHES_BY_ID[beach_id]
