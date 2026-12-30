import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_DIR = ROOT / "source_articles"
OUT = ROOT / "knowledge_base"
SOURCE_DIR.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

TERMS = {
    "Anakin Skywalker": "Draven Vale",
    "Darth Vader": "Xarn Velgor",
    "Luke Skywalker": "Tarin Vale",
    "Leia Organa": "Nyra Solenne",
    "Han Solo": "Cael Orven",
    "Obi-Wan Kenobi": "Iven Morcal",
    "Yoda": "Mura Senn",
    "Palpatine": "Veyran Mord",
    "Ahsoka Tano": "Lysa Thoren",
    "Boba Fett": "Marek Voss",
    "Kylo Ren": "Zorik Ren",
    "Chewbacca": "Bronn Kett",
    "Poe Dameron": "Selin Jaro",
    "Rey": "Kessa Varin",
    "Finn": "Orun Raal",
    "Queen Amidala": "Queen Nalia",
    "Trade Federation": "Outer Trade Guild",
    "Clone Wars": "Sector Wars",
    "Mos Eisley": "Dusthaven Port",
    "Echo Base": "Frostline Base",
    "BB-8": "B8-Signal",
    "Ewoks": "Treefolk",
    "R2-D2": "Q2-Rune",
    "C-3PO": "Cera-30",
    "Millennium Falcon": "Silver Comet",
    "Death Star": "Void Core",
    "TIE Fighter": "Shade-wing",
    "X-wing": "Raven-wing",
    "lightsaber": "Fluxblade",
    "Jedi": "Auralis",
    "Sith": "Umbrari",
    "The Force": "Synth Flux",
    "Force": "Synth Flux",
    "Hyperspace": "Phaseway",
    "Hyperdrive": "Phase engine",
    "Galactic Republic": "Meridian Concord",
    "Rebel Alliance": "Aurora Compact",
    "First Order": "Black Regent",
    "Resistance": "Free Horizon",
    "Empire": "Obsidian Dominion",
    "Imperial": "Dominion",
    "Republic": "Concord",
    "stormtrooper": "Dominion trooper",
    "Mandalorian": "Ferradi",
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
    "Skywalker": "Vale",
    "Star Wars": "Nova Meridian",
}

# Original, purpose-written source cards. They are not copied from external articles;
# the mapping below transforms their canonical terms into the private fictional setting.
SOURCE_ARTICLES = [
    ("xarn_velgor", "Darth Vader", """Darth Vader was once Anakin Skywalker, a gifted pilot whose fear of loss made him vulnerable to Palpatine's promises. After falling to the Sith, he became an enforcer of the Empire and hunted the Rebel Alliance. His black armor sustained injuries from an earlier duel, while his mechanical breathing became an unmistakable warning. Vader's pursuit of Luke Skywalker complicates his service to the Emperor: Luke is his son, and their conflict exposes the person beneath the title. The Death Star's destruction and later confrontations gradually weaken the Emperor's control over him. Vader ultimately turns against Palpatine to save Luke, accepting the cost of that choice. His history links political violence, family loyalty, and the possibility that a feared opponent can change."""),
    ("tarin_vale", "Luke Skywalker", """Luke Skywalker begins as a farm youth on Tatooine, looking beyond a life spent repairing equipment and watching distant traffic. The droid R2-D2 carries a message that draws him into the Rebel Alliance and brings him to Obi-Wan Kenobi. Obi-Wan Kenobi trains Luke Skywalker in the Force, emphasizing patience and attention rather than only combat skill. He later trains with Yoda on Dagobah, where a vision warns him that anger can shape his decisions. Luke confronts Darth Vader and learns that Vader is his father. Instead of defeating him through hatred, Luke refuses to abandon him. That choice helps break Palpatine's hold and makes Luke's story as much about mercy and self-control as about the rebellion's military victories."""),
    ("nyra_solenne", "Leia Organa", """Leia Organa is a political leader whose work begins with the defense of Alderaan and continues through the Rebel Alliance's struggle against the Empire. She hides the Death Star plans in R2-D2 and sends the droid to find Obi-Wan Kenobi, creating the chain of events that brings Luke Skywalker into the conflict. Leia is decisive under pressure, negotiates with allies, and challenges leaders when their plans endanger others. She is also the twin sister of Luke, a fact discovered during their fight against Darth Vader. Later, Leia helps organize the Resistance against the First Order. Her leadership combines strategic judgment with personal courage, and she repeatedly treats cooperation as essential rather than optional."""),
    ("cael_orven", "Han Solo", """Han Solo is a pragmatic smuggler and pilot who initially treats the rebellion as someone else's problem. He owns the Millennium Falcon with Chewbacca and accepts dangerous transport work to pay debts and evade Imperial patrols. The ship is old and temperamental, but Han knows how to coax speed from its Hyperdrive and how to improvise repairs. His first choice to leave Luke Skywalker and Leia Organa behind appears to confirm his self-interest. He returns when the Rebel Alliance is in danger, and that decision begins a longer commitment. Han's confidence can conceal uncertainty, yet his loyalty grows through action. His partnership with Leia and friendship with Luke turn a hired pilot into a dependable member of the rebellion."""),
    ("iven_morcal", "Obi-Wan Kenobi", """Obi-Wan Kenobi is a Jedi teacher who survives the collapse of the Galactic Republic and keeps watch over Luke Skywalker on Tatooine. He introduces Luke to the Force and gives him a lightsaber associated with the family's past. Obi-Wan Kenobi trains Luke Skywalker in patience, attention, and the responsibilities of the Force. Kenobi once trained Anakin Skywalker, and their later duel on Mustafar leaves Anakin gravely injured and transformed into Darth Vader. The failure weighs on Kenobi, but he continues to protect the next generation rather than seeking political power. He guides Luke during the rescue of Leia Organa and confronts Vader aboard the Death Star. Kenobi's death becomes a turning point: his teaching continues through memory, advice, and Luke's own choices."""),
    ("mura_senn", "Yoda", """Yoda is an ancient Jedi master whose small stature contrasts with his standing in the Jedi Order. During the Clone Wars he serves as a leader of the Galactic Republic, but the fall of the Order forces him into hiding on Dagobah. When Luke Skywalker arrives, Yoda first tests his patience and humility rather than his strength. Training emphasizes concentration, emotional discipline, and the consequences of acting from fear. Yoda's earlier confidence in institutional authority is complicated by the Jedi defeat, and he acknowledges that the Order failed to understand the threat around it. He later advises Luke not to let anger determine his response to Darth Vader. Yoda's lessons are memorable because they challenge assumptions, not because they promise an easy victory."""),
    ("veyran_mord", "Palpatine", """Palpatine rises from political office to become the central authority behind the transformation of the Galactic Republic into the Empire. He presents himself as a defender of order while secretly cultivating the Sith and steering the Clone Wars toward emergency rule. His strategy relies on institutions, misinformation, and the gradual isolation of opponents rather than open force alone. Palpatine manipulates Anakin Skywalker by exploiting his fear of losing people he loves, then gives him the identity of Darth Vader. He later oversees the Death Star as a tool of intimidation and seeks to make Luke Skywalker a successor. Palpatine's power depends on others believing resistance is futile. Vader's final intervention shows that this control is not absolute."""),
    ("kessa_varin", "Rey", """Rey grows up on the desert world of Jakku, surviving by scavenging parts from abandoned ships. She meets BB-8, whose recorded map and messages connect her to the Resistance and to an unfinished conflict with the First Order. Rey discovers an unusual sensitivity to the Force and seeks guidance from Luke Skywalker, who has withdrawn after a devastating failure. Her training is difficult because she wants quick certainty about her identity and purpose. Kylo Ren offers answers that would place her under his control, but Rey rejects that path. She later learns that her family history does not dictate her choices. Rey's arc is about choosing a community and responsibility for herself, not inheriting a destiny without question."""),
    ("orun_raaal", "Finn", """Finn is taken from his family as a child and trained as a stormtrooper for the First Order. During a mission on Jakku, he refuses to participate in a massacre and escapes with Poe Dameron. His defection is not a single heroic gesture but the beginning of a difficult change: Finn must learn to trust others and to act for more than his own survival. He helps the Resistance, forms a close friendship with Rey, and confronts the military system that raised him. Finn's knowledge of First Order bases and procedures proves useful, while his doubts make him attentive to other conscripts. His choices show that people can reject an institution even when it has shaped their entire life."""),
    ("selin_jaro", "Poe Dameron", """Poe Dameron is a skilled pilot who serves the Resistance and takes high-risk assignments against the First Order. He flies an X-wing and is known for quick decisions in combat, but his confidence can become impatience when command requires restraint. Poe's early mission to recover information from Jakku connects him with Finn and the droid BB-8. Later, disagreements with Resistance leadership teach him that courage alone does not make a sound plan. He learns to share responsibility and to consider the people affected by a maneuver, not just its tactical result. Poe's development preserves his daring while making him a more thoughtful commander. His story explores how a talented individual becomes accountable to a team."""),
    ("void_core", "Death Star", """The Death Star is an immense Imperial battle station designed to destroy a planet with a concentrated superlaser. Its size, military garrison, and ability to travel between systems make it both a weapon and a political threat. The Empire expects fear to discourage resistance, but the station's scale also creates vulnerabilities: maintenance routes, exposed exhaust infrastructure, and dependence on centralized command. Rebel intelligence obtains technical plans and identifies a narrow attack path. Luke Skywalker joins the assault and uses the Force to make a difficult shot after conventional targeting fails. The station is destroyed, demonstrating that a smaller force can defeat a seemingly invulnerable system when it studies the design carefully and coordinates its actions."""),
    ("synth_flux", "The Force", """The Force is an energy field that connects living beings and can be perceived by people with unusual sensitivity. Jedi teachings frame it as a responsibility that requires discipline, empathy, and attention to life beyond oneself. The Sith instead seek to bend it toward personal power, often intensifying fear and anger. The Force does not remove uncertainty or guarantee success; Luke Skywalker's training shows how distraction and impatience can distort judgment. Different teachers explain it through experience rather than a single technical formula. Its influence appears in perception, reflexes, and a sense of connection, but the ethical choices of a practitioner remain their own. The conflict over the Force mirrors the wider struggle between service and domination."""),
    ("raven_wing", "X-wing", """The X-wing is a versatile Rebel starfighter built for both interception and precision attack. Its four laser cannons and proton torpedoes let a small squadron challenge larger Imperial craft, while its astromech socket provides navigation assistance and helps manage repairs. In attack formation, the wings open into an X shape, improving the fighter's firing arrangement. Pilots still need coordination, clear communication, and a realistic escape plan; equipment cannot compensate for poor tactics. Luke Skywalker's trench run against the Death Star becomes the most famous example of the craft's role. X-wings remain useful because they balance speed, protection, and a payload that can threaten strategic targets."""),
    ("shade_wing", "TIE Fighter", """The TIE Fighter is a compact Imperial interceptor recognizable by its paired solar panels and spherical cockpit. It is designed for speed and mass deployment, not long independent journeys: standard versions lack a hyperdrive and rely on a carrier or nearby base. That limitation reflects Imperial doctrine, which values centralized logistics and numerical advantage. The cockpit gives the pilot limited protection, and the craft's short-range weapons reward disciplined formation flying. Rebel pilots can exploit weaknesses when TIEs are separated from support or drawn into unfavorable terrain. The fighter's sound and silhouette are used to make Imperial presence feel immediate. Its design shows how a machine can reflect the priorities and assumptions of the organization that fields it."""),
    ("silver_comet", "Millennium Falcon", """The Millennium Falcon is a heavily modified freighter piloted by Han Solo and co-piloted by Chewbacca. Its exterior looks battered, and its systems often require improvised repair, but its upgraded Hyperdrive gives it exceptional speed on long routes. Hidden compartments help the crew transport passengers or cargo without attracting attention. The ship is not invulnerable: its reliability depends on maintenance, a skilled crew, and Han's willingness to take unconventional routes. The Falcon carries Luke Skywalker and Leia Organa during several pivotal missions, making it a home as well as a vehicle. Its reputation grows from a combination of mechanical modifications, close teamwork, and a pilot who knows when to trust an unlikely plan."""),
    ("fluxblade", "lightsaber", """A lightsaber is an energy weapon built around a contained plasma blade and a focusing crystal. Jedi traditionally carry one as a tool of defense, although the weapon's lethality demands careful training and restraint. Construction is personal: a practitioner must understand the hilt, crystal, and controls before using the blade safely. The color of a blade does not by itself determine a person's ethics or rank. Training requires awareness of distance and movement because a small mistake can cause severe injury. Obi-Wan Kenobi passes a lightsaber to Luke Skywalker as part of a broader introduction to his family history. The weapon's symbolism comes from the responsibility attached to wielding it, not simply from its appearance."""),
    ("soryn", "Tatooine", """Tatooine is a remote desert world with twin suns, scattered settlements, and harsh stretches of open terrain. Moisture farming and salvage work support many residents, while crime syndicates exploit the distance from central authorities. Luke Skywalker grows up on a farm there, where daily repair work gives him practical mechanical skills but few opportunities to travel. Mos Eisley spaceport brings smugglers, travelers, and bounty hunters into contact. The planet's isolation makes it easy for powerful people to hide, but it also means local residents must depend on one another. Tatooine's environment shapes the story's early tone: survival is routine, information travels slowly, and the wider galaxy seems distant until a small droid changes Luke's plans."""),
    ("heliox", "Coruscant", """Coruscant is a densely developed city-planet whose surface is covered by layers of buildings, transit routes, and government institutions. It serves as the political center of the Galactic Republic and later the Empire, concentrating administration in one place. The Senate chamber makes public debate visible, yet Palpatine demonstrates how procedure can be manipulated from within. Beneath the monumental districts are older structures and communities that receive less attention from political leaders. Travel across the planet depends on coordinated traffic systems, while security and information are shaped by central authorities. Coruscant represents both the potential of a shared civic center and the risk of placing too much power in institutions far removed from ordinary residents."""),
    ("mossvar", "Dagobah", """Dagobah is a humid, swamp-covered planet where dense vegetation and dangerous wildlife make travel difficult. Yoda chooses it as a hiding place after the Jedi Order is destroyed, partly because its living environment obscures the traces of his presence. Luke Skywalker finds little comfort there: the terrain is muddy, supplies are scarce, and the unfamiliar landscape frustrates his impatience. The planet's obscurity allows a teacher to withdraw from political conflict, but isolation can also leave a person detached from events elsewhere. Luke's training on Dagobah mixes practical exercises with visions that reveal his fears. The location becomes inseparable from a lesson about facing inner weakness rather than expecting a comfortable setting for growth."""),
    ("cryova", "Hoth", """Hoth is a frozen planet with severe weather, ice fields, and few natural comforts. The Rebel Alliance establishes Echo Base there because the remote location helps conceal its operations after the Death Star battle. Cold conditions complicate transport, maintenance, and communications, so the base depends on careful preparation and local knowledge. When Imperial forces discover the outpost, the rebels use tow cables and coordinated ground tactics to slow the advancing walkers. The defense buys time for evacuation but cannot hold the position indefinitely. Hoth's campaign demonstrates the difference between winning time and winning territory. A successful retreat requires logistics, clear priorities, and a willingness to leave equipment behind to protect people."""),
    ("viridia", "Endor", """Endor is a forest moon covered by dense woodland and inhabited by the Ewoks, whose communities understand the terrain better than visiting armies. The Empire builds a shield generator there to protect the second Death Star, placing a strategic installation in an environment it does not fully control. Han Solo's team seeks local assistance, and the Ewoks use traps and knowledge of the forest to challenge better-equipped troops. The battle shows how technology can fail when its operators underestimate people and surroundings. Endor's forest is not merely scenery: paths, trees, and community cooperation shape the outcome. The victory depends on alliances across different groups rather than on a single weapon or heroic action."""),
    ("lyradis", "Naboo", """Naboo is a world of lakes, green landscapes, and established civic institutions. Its government is led by an elected monarch, and its communities include both human residents and the Gungan people, whose underwater cities have distinct traditions. A Trade Federation blockade creates a crisis that exposes the limits of diplomacy when one party uses economic pressure and military force together. Queen Amidala seeks allies and eventually returns to organize a defense with the Gungans. Cooperation requires acknowledging earlier distrust rather than treating one group as a convenient resource. Naboo's story emphasizes the value of negotiation and local partnership, while also showing that peaceful institutions need practical plans for responding to coercion."""),
    ("pelora", "Alderaan", """Alderaan is known for its commitment to diplomacy, education, and a peaceful civic culture. Leia Organa is raised there and carries its political traditions into the Rebel Alliance. The Empire destroys the planet with the Death Star as a public display of power, killing its population and erasing a center of culture. The act does not create obedience; instead, it makes the cost of Imperial rule unmistakable to people who had hoped to remain outside the conflict. Leia's response is shaped by grief but also by continued work for a different political future. Alderaan's loss is remembered not as a tactical event alone, but as a warning about what happens when authority faces no effective restraint."""),
    ("kharos", "Jakku", """Jakku is a desert world marked by the wreckage of a major battle and the salvage economy that grows around it. Rey survives by collecting components from crashed ships and exchanging them for food. The remains of military hardware make history physically present while many residents have little power over the forces that shaped it. A settlement's water and supply arrangements can become tools of control when merchants hold scarce resources. BB-8's arrival interrupts Rey's routine and draws her into events involving the Resistance and the First Order. Jakku's landscape is both a place of hardship and a source of technical knowledge: Rey learns to identify useful parts, repair equipment, and navigate danger."""),
    ("phaseway", "Hyperspace", """Hyperspace is a mode of travel that allows ships to cross interstellar distances much faster than ordinary spaceflight. A ship's hyperdrive calculates and executes a route, but navigation still depends on reliable charts, working equipment, and awareness of obstacles. Poor planning can turn a short trip into a dangerous one, and mechanical failure may strand a crew far from help. Han Solo's reputation rests partly on getting the Millennium Falcon through routes other pilots avoid, though speed never makes the ship immune to risk. Hyperspace connects distant communities and enables commerce, military movement, and rescue. Control of routes can therefore have political consequences, especially when blockades restrict who is able to travel."""),
    ("auralis_order", "Jedi", """The Jedi Order is a tradition of Force-sensitive guardians who train in study, mediation, and protection. Its members serve the Galactic Republic for generations, but their close relationship with political institutions becomes a weakness when the Republic is transformed from within. Jedi training encourages emotional discipline, yet fear of attachment can also make it difficult for members to recognize one another's needs. Obi-Wan Kenobi and Yoda preserve parts of the tradition after the purge, while Luke Skywalker later questions whether the old order should simply be restored. The Jedi legacy is not a single set of techniques: it includes teachings, failures, relationships, and choices about how power should be used."""),
    ("umbrari", "Sith", """The Sith are practitioners who seek to use the Force through domination, fear, and personal ambition. Their history includes conflict with the Jedi, but their most effective strategy is often political influence rather than open confrontation. Palpatine conceals his identity while building authority inside the Republic, then uses emergency powers to create the Empire. The Sith emphasis on a master and apprentice concentrates knowledge and power in a narrow chain of command. That structure can create intense loyalty but also invites betrayal when an apprentice sees an opportunity to replace a master. Darth Vader's eventual choice against Palpatine exposes the contradiction at the heart of Sith control: coercion may secure obedience, but it cannot guarantee lasting allegiance."""),
    ("obsidian_dominion", "Empire", """The Galactic Empire replaces the Republic after a manufactured crisis and consolidates authority around Palpatine. It governs through military occupation, surveillance, and the promise that centralized control will prevent further instability. The Death Star is its most visible instrument of coercion, but bureaucratic pressure and local garrisons affect daily life across the galaxy. Imperial institutions reward compliance and punish dissent, making it difficult for citizens to organize openly. The Empire's apparent strength depends on logistics and fear; both can be disrupted when communities share information and coordinate resistance. Its collapse is not immediate after one battle, and the transition that follows requires political work as well as military victory."""),
    ("aurora_compact", "Rebel Alliance", """The Rebel Alliance brings together local groups that oppose the Empire for different reasons. Its members share intelligence, supplies, and military operations, but they do not always agree on strategy or priorities. The alliance's decentralized structure makes it harder for the Empire to remove every leader at once, while also making communication and coordination challenging. Leia Organa helps turn scattered resistance into an organized movement, and pilots such as Luke Skywalker carry out missions that depend on many unseen contributors. The destruction of the Death Star becomes a major victory, yet the alliance still must build legitimate institutions afterward. Its strength comes from cooperation among people who retain their own communities and viewpoints."""),
    ("q2_rune", "R2-D2", """R2-D2 is an astromech droid designed to assist starship crews with navigation, repair, and access to electronic systems. Its compact body can carry tools and recorded data, allowing it to work in places too small or dangerous for a person. R2-D2 transports a message from Leia Organa to Obi-Wan Kenobi and later carries technical plans needed by the Rebel Alliance. The droid's resourcefulness often changes a situation before its human companions understand what is happening. It communicates through tones and movement rather than ordinary speech, so people who know it learn to interpret its signals. R2-D2's long service demonstrates how a machine's practical capabilities and accumulated relationships can become central to a mission."""),
]


def replace_terms(text: str) -> str:
    for source, replacement in sorted(TERMS.items(), key=lambda item: len(item[0]), reverse=True):
        pattern = re.compile(rf"(?<!\w){re.escape(source)}(?!\w)", re.IGNORECASE)
        text = pattern.sub(replacement, text)
    return text


def main():
    (ROOT / "terms_map.json").write_text(
        json.dumps(TERMS, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    for slug, source_title, body in SOURCE_ARTICLES:
        source_text = f"# {source_title}\n\n{body.strip()}\n"
        (SOURCE_DIR / f"{slug}.md").write_text(source_text, encoding="utf-8")
        fictional_text = replace_terms(source_text)
        if len(fictional_text.split()) < 100:
            raise ValueError(f"{slug} source article has fewer than 100 words")
        (OUT / f"{slug}.md").write_text(fictional_text, encoding="utf-8")

    (ROOT / "README.md").write_text(
        "# Задание 2. Фиктивная база знаний\n\n"
        "Подготовлены 30 собственных кратких source-карточек в `source_articles/` (не копии внешних статей). "
        "Скрипт сохраняет их и применяет к заголовкам и полному тексту словарь замен `terms_map.json`, "
        "создавая приватизированный мир Nova Meridian в `knowledge_base/`.\n\n"
        "Запуск повторной генерации: `python task2/prepare_knowledge_base.py`.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
