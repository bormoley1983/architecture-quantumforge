import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "knowledge_base"
OUT.mkdir(parents=True, exist_ok=True)

TERMS = {
    "Darth Vader": "Xarn Velgor",
    "Luke Skywalker": "Tarin Vale",
    "Leia Organa": "Nyra Solenne",
    "Han Solo": "Cael Orven",
    "Obi-Wan Kenobi": "Iven Morcal",
    "Yoda": "Mura Senn",
    "Palpatine": "Veyran Mord",
    "Rey": "Kessa Varin",
    "Finn": "Orun Raal",
    "Poe Dameron": "Selin Jaro",
    "Jedi": "Auralis",
    "Sith": "Umbrari",
    "The Force": "Synth Flux",
    "Death Star": "Void Core",
    "X-wing": "Raven-wing",
    "TIE Fighter": "Shade-wing",
    "Millennium Falcon": "Silver Comet",
    "lightsaber": "fluxblade",
    "Lightsaber": "Fluxblade",
    "Skywalker": "Vale",
    "Star Wars": "Nova Meridian",
    "Empire": "Obsidian Dominion",
    "Rebel Alliance": "Aurora Compact",
    "Galactic Republic": "Meridian Concord",
    "First Order": "Black Regent",
    "Resistance": "Free Horizon",
    "Tatooine": "Soryn",
    "Coruscant": "Heliox",
    "Dagobah": "Mossvar",
    "Hoth": "Cryova",
    "Endor": "Viridia",
    "Naboo": "Lyradis",
    "Alderaan": "Pelora",
    "Jakku": "Kharos",
    "Mustafar": "Pyraxis",
    "droid": "automaton",
    "Droid": "Automaton",
    "Hyperspace": "Phaseway",
    "Hyperdrive": "Phase engine",
    "Mandalorian": "Ferradi",
    "Chewbacca": "Bronn Kett",
    "R2-D2": "Q2-Rune",
    "C-3PO": "Cera-30",
    "Anakin Skywalker": "Draven Vale",
    "Ahsoka Tano": "Lysa Thoren",
    "Boba Fett": "Marek Voss",
    "Kylo Ren": "Zorik Ren",
}

ENTITIES = [
    ("xarn_velgor", "Xarn Velgor", "A former star pilot transformed by Synth Flux, Xarn Velgor serves the Obsidian Dominion as its most feared enforcer."),
    ("tarin_vale", "Tarin Vale", "Tarin Vale grows up on Soryn and discovers a family connection to the fallen Auralis order."),
    ("nyra_solenne", "Nyra Solenne", "Nyra Solenne is a diplomatic leader of the Aurora Compact and the twin of Tarin Vale."),
    ("cael_orven", "Cael Orven", "Cael Orven pilots the Silver Comet and joins the Aurora Compact after smuggling cargo across Heliox."),
    ("iven_morcal", "Iven Morcal", "Iven Morcal trains Tarin Vale and protects the hidden archives of the Auralis."),
    ("mura_senn", "Mura Senn", "Mura Senn is an ancient Synth Flux master who teaches restraint on the moss-covered world Mossvar."),
    ("veyran_mord", "Veyran Mord", "Veyran Mord consolidates the Meridian Concord into the Obsidian Dominion and manipulates the Umbrari."),
    ("kessa_varin", "Kessa Varin", "Kessa Varin is a desert scavenger from Kharos who uncovers a fragment of the lost Auralis legacy."),
    ("orun_raaal", "Orun Raal", "Orun Raal defects from the Black Regent and becomes a reconnaissance specialist for the Free Horizon."),
    ("selin_jaro", "Selin Jaro", "Selin Jaro leads daring fighter runs and is known for piloting a Raven-wing beyond sensor range."),
    ("void_core", "Void Core", "The Void Core is a mobile battlestar carrying a planet-scale particle beam and a rotating garrison."),
    ("synth_flux", "Synth Flux", "Synth Flux is an energy field cultivated by Auralis and Umbrari practitioners to guide perception and action."),
    ("raven_wing", "Raven-wing", "The Raven-wing is a compact assault fighter with split stabilizers and a direct Phase engine."),
    ("shade_wing", "Shade-wing", "The Shade-wing is a mass-produced interceptor used by the Obsidian Dominion in tight formation."),
    ("silver_comet", "Silver Comet", "The Silver Comet is a fast courier ship whose hidden compartments conceal cargo and personnel."),
    ("fluxblade", "Fluxblade", "A fluxblade is a plasma edge balanced by a Synth Flux crystal and used by Auralis guardians."),
    ("soryn", "Soryn", "Soryn is a desert moon ringed by old mining settlements, with two suns and scarce water."),
    ("heliox", "Heliox", "Heliox is a vertically layered city-world and the political center of the Meridian Concord."),
    ("mossvar", "Mossvar", "Mossvar is a humid frontier planet where dense flora hides a preserved Auralis retreat."),
    ("cryova", "Cryova", "Cryova is an icy relay world defended by the Aurora Compact in a major winter campaign."),
    ("viridia", "Viridia", "Viridia is a forest moon inhabited by the treefolk and used as a hidden compact base."),
    ("lyradis", "Lyradis", "Lyradis is a peaceful lake planet whose royal palace becomes the birthplace of the Meridian reforms."),
    ("pelora", "Pelora", "Pelora is a diplomatic garden planet destroyed as a demonstration by the Void Core."),
    ("kharos", "Kharos", "Kharos is a salvage-covered desert world abandoned after the collapse of an orbital fleet."),
    ("phaseway", "Phaseway", "Phaseway is the artificial folding of normal space that allows ships to cross distant systems."),
    ("auralis_order", "Auralis Order", "The Auralis Order is a network of Synth Flux practitioners committed to knowledge, mediation and defense."),
    ("umbrari", "Umbrari", "The Umbrari seek power through fear and conversion of Synth Flux into a tool of domination."),
    ("obsidian_dominion", "Obsidian Dominion", "The Obsidian Dominion is an authoritarian government built from the remnants of the Meridian Concord."),
    ("aurora_compact", "Aurora Compact", "The Aurora Compact is a decentralized resistance movement defending regional self-rule."),
    ("q2_rune", "Q2-Rune", "Q2-Rune is an archive automaton carrying encrypted star charts and technical records."),
]

for slug, title, opening in ENTITIES:
    extra = (
        f"\n\n## Role\n"
        f"{title} matters to the conflict because its history connects migration, leadership and the control of Synth Flux. "
        f"Local records describe repeated alliances, failed negotiations and technical dependencies."
        f"\n\n## Important facts\n"
        f"- The entity belongs to the Nova Meridian fictional setting.\n"
        f"- Records identify {title} as a primary or secondary actor in regional events.\n"
        f"- The current status is tied to the surviving archives of the Aurora Compact.\n"
        f"- Transport and communication are enabled by the Phaseway network."
    )
    (OUT / f"{slug}.md").write_text(f"# {title}\n\n{opening}{extra}\n", encoding="utf-8")

ROOT.joinpath("terms_map.json").write_text(json.dumps(TERMS, ensure_ascii=False, indent=2), encoding="utf-8")

(ROOT / "README.md").write_text(
    "# Задание 2. Фиктивная база знаний\n\n"
    "Источник выбранной вселенной: Star Wars, переименованный в Nova Meridian.\n"
    "Все документы расположены в `knowledge_base/`; замены ключевых имён, планет, рас, оружия и технологий приведены в `terms_map.json`.\n"
    "Запуск генерации: `python prepare_knowledge_base.py`.\n",
    encoding="utf-8",
)

