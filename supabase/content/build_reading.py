"""IELTS Reading testlari mazmunini SQL'ga aylantiradi.
Ishga tushirish: python3 build_reading.py > reading_content.sql
Har bir test: exam_sections (matn) + exercises (savollar) + exercise_answers (javoblar) + exam_items (tartib).
Matnlar va savollar Mocklify uchun original yozilgan."""
import json, uuid

TFNG_INSTR = ("Do the following statements agree with the information given in the passage? Write TRUE if the "
              "statement agrees with the information, FALSE if the statement contradicts the information, "
              "or NOT GIVEN if there is no information on this.")
MCQ_INSTR = "Choose the correct letter, A, B, C or D."

def completion_instr(words):
    return f"Complete the sentences below. Choose NO MORE THAN {words} from the passage for each answer."

TESTS = [
  {
    "number": 1,
    "title": "Why Some Cities Paint Their Roofs White",
    "paragraphs": [
      ("A", "On a summer afternoon, a dark asphalt roof can reach temperatures above 80°C, while a white roof under the same sun may stay close to the temperature of the surrounding air. This difference lies at the heart of a movement that has spread from Los Angeles to Ahmedabad: the 'cool roof'. The idea is simple. Dark surfaces absorb most of the sunlight that falls on them and turn it into heat; light-coloured surfaces reflect much of it back into the sky. A roof that reflects more sunlight keeps the building beneath it cooler and releases less heat into the street."),
      ("B", "The effect matters because cities are already warmer than the countryside around them. Roads, car parks and buildings store heat during the day and release it slowly at night, a phenomenon known as the urban heat island. In large cities, evening temperatures can be several degrees higher than in nearby farmland. During heatwaves, this extra warmth is more than uncomfortable: it raises demand for air conditioning, strains electricity networks and increases the risk of heat-related illness, particularly among elderly people living alone."),
      ("C", "Measured results from early projects were encouraging. In one study of single-storey houses, painting the roof white lowered indoor temperatures on hot days by between one and two degrees, and in homes without air conditioning the difference felt considerably greater to residents. Buildings with air conditioning used less electricity for cooling, with savings commonly reported in the range of 10 to 20 per cent. The benefits were largest for low buildings with large roof areas, such as warehouses, schools and single-family homes, where the roof makes up a high proportion of the surface exposed to the sun."),
      ("D", "Cost is a major reason for the approach's popularity. Reflective coatings can be applied to many existing roofs with brushes or rollers, and the materials are relatively cheap. In Ahmedabad, India, a city that regularly experiences temperatures above 45°C, a heat action plan launched after a deadly heatwave included painting the tin roofs of thousands of homes in low-income neighbourhoods with lime-based white paint. Volunteers and local organisations carried out much of the work, which made it possible to cover large areas quickly."),
      ("E", "Cool roofs are not a perfect solution, however. In cities with cold winters, a reflective roof can increase heating needs, since the building gains less warmth from the winter sun; for this reason, the approach is generally recommended for places where cooling needs outweigh heating needs. Maintenance is another issue. White surfaces lose some of their reflectiveness as dust and pollution build up, so roofs may need cleaning or recoating every few years. Some residents also object to the glare from bright roofs on neighbouring buildings."),
      ("F", "Researchers increasingly see cool roofs as one tool among several. Planting trees, adding green roofs covered with vegetation and using lighter materials for pavements can all reduce urban heat, and each works best in different conditions. What makes white roofs attractive, according to many city planners, is that they can be introduced quickly, building by building, without waiting for large public projects. As summers grow hotter, that speed may prove to be their greatest advantage."),
    ],
    "tfng": [
      ("A white roof can stay at almost the same temperature as the surrounding air on a hot day.", "TRUE", "Paragraph A: a white roof 'may stay close to the temperature of the surrounding air'."),
      ("Cities lose their heat more quickly than farmland at night.", "FALSE", "Paragraph B: buildings 'release it slowly at night', so cities stay warmer than farmland."),
      ("Elderly people who live alone face particular risks during heatwaves.", "TRUE", "Paragraph B mentions the risk 'particularly among elderly people living alone'."),
      ("Cool roofs were first introduced in Los Angeles.", "NOT GIVEN", "Paragraph A says the movement spread from Los Angeles to Ahmedabad, but not where it started."),
      ("The roof painting in Ahmedabad was paid for entirely by the national government.", "NOT GIVEN", "Paragraph D describes who did the work, not who paid for it."),
    ],
    "mcq": [
      ("According to paragraph C, the greatest benefits of cool roofs are found in", ["tall office buildings", "low buildings with large roofs", "homes with air conditioning", "buildings in shaded streets"], 1, "Paragraph C: 'The benefits were largest for low buildings with large roof areas'."),
      ("Electricity savings for cooling were commonly reported as", ["1 to 2 per cent", "5 to 10 per cent", "10 to 20 per cent", "more than 45 per cent"], 2, "Paragraph C: 'savings commonly reported in the range of 10 to 20 per cent'."),
      ("What was used on the roofs of homes in Ahmedabad?", ["reflective metal sheets", "lime-based white paint", "plants and soil", "special roof tiles"], 1, "Paragraph D: roofs were painted 'with lime-based white paint'."),
      ("Why are cool roofs less suitable for cities with cold winters?", ["They are difficult to clean in snow.", "They can increase heating needs.", "They cause more glare in winter.", "Their paint does not dry in the cold."], 1, "Paragraph E: 'a reflective roof can increase heating needs'."),
    ],
    "completion_words": "TWO WORDS",
    "completion": [
      ("Dark surfaces turn most of the sunlight they absorb into ______.", ["heat"], "Paragraph A: dark surfaces absorb sunlight 'and turn it into heat'."),
      ("Reflective coatings can be applied to existing roofs with brushes or ______.", ["rollers"], "Paragraph D: 'with brushes or rollers'."),
      ("White roofs become less reflective as ______ and pollution build up.", ["dust"], "Paragraph E: 'as dust and pollution build up'."),
      ("Roofs that are covered with vegetation are called ______.", ["green roofs", "green roof"], "Paragraph F: 'green roofs covered with vegetation'."),
    ],
  },
  {
    "number": 5,
    "title": "The Return of the Grey Wolf",
    "paragraphs": [
      ("A", "For most of the twentieth century, the grey wolf was absent from large parts of Europe and North America. Farmers saw wolves as a threat to livestock, governments paid rewards for killing them, and by the 1930s the animals had disappeared from countries such as Germany, France and much of the western United States. Today, wolves are returning. Populations have grown steadily since the 1970s, and in Europe alone the number of wolves is now estimated at more than 20,000."),
      ("B", "Several changes made this recovery possible. Legal protection was the first. International agreements and national laws in the 1970s and 1980s made hunting wolves illegal or strictly controlled in many countries. At the same time, people were leaving the countryside for cities, and large areas of farmland were turning back into forest. Deer, wild boar and other animals that wolves hunt became more numerous, providing a reliable source of food."),
      ("C", "Wolves are also remarkable travellers. Young wolves usually leave the pack they were born into when they are between one and two years old, and some cover hundreds of kilometres in search of a territory and a partner. One young male fitted with a tracking collar crossed from Italy into France and then Switzerland in a matter of months. This ability to disperse means that once a population is protected, wolves can recolonise areas far from where they started, often without any help from people."),
      ("D", "In the United States, the best-known return was not natural. In 1995 and 1996, scientists released 41 wolves captured in Canada into Yellowstone National Park, where the species had been absent for about seventy years. Researchers have since studied how the wolves affected the park. Elk numbers fell, and some studies reported that young trees along rivers grew back in places where elk had previously fed heavily. However, scientists continue to debate how much of this change was caused by wolves and how much by other factors, such as drought and the return of bears."),
      ("E", "Not everyone welcomes the wolf's comeback. Sheep farmers in particular report losses, and in some regions attacks on livestock have risen as wolf numbers have grown. Governments have responded in different ways: compensation payments for animals killed, financial support for electric fences, and the use of trained guard dogs that live with flocks. Where these measures are applied consistently, losses tend to fall, although they rarely disappear completely."),
      ("F", "The wolf's future will depend less on biology than on people. The species has shown that it can survive close to roads, towns and farms if it is not hunted. The question is whether rural communities and conservationists can agree on how to share the landscape. In several countries, that discussion has become a political issue, with arguments over whether wolf numbers should be limited by controlled hunting. For an animal once almost removed from much of its range, simply being part of the debate is a sign of how far it has come back."),
    ],
    "tfng": [
      ("By the 1930s, wolves had disappeared from Germany.", "TRUE", "Paragraph A: 'by the 1930s the animals had disappeared from countries such as Germany'."),
      ("The area covered by forest decreased as people moved to cities.", "FALSE", "Paragraph B: farmland was 'turning back into forest', so forest increased."),
      ("Young wolves usually leave their pack before they are one year old.", "FALSE", "Paragraph C: they leave 'between one and two years old'."),
      ("The wolf tracked from Italy eventually returned to Italy.", "NOT GIVEN", "Paragraph C describes his journey to France and Switzerland, but not whether he returned."),
      ("Most local people supported the release of wolves into Yellowstone.", "NOT GIVEN", "Paragraph D does not describe local opinion about the release."),
    ],
    "mcq": [
      ("Where were the wolves released into Yellowstone captured?", ["Italy", "Canada", "France", "another US national park"], 1, "Paragraph D: '41 wolves captured in Canada'."),
      ("How many wolves were released into Yellowstone in 1995 and 1996?", ["20", "41", "70", "1,995"], 1, "Paragraph D: 'scientists released 41 wolves'."),
      ("What do scientists still debate about Yellowstone?", ["whether elk numbers fell", "whether the wolves survived", "how much of the change in the park was caused by wolves", "why bears left the park"], 2, "Paragraph D: scientists 'continue to debate how much of this change was caused by wolves'."),
      ("Which way of protecting livestock is NOT mentioned in paragraph E?", ["compensation payments", "electric fences", "guard dogs", "keeping flocks indoors"], 3, "Paragraph E mentions compensation, electric fences and guard dogs, but not keeping animals indoors."),
    ],
    "completion_words": "ONE WORD",
    "completion": [
      ("Deer and wild boar gave wolves a reliable source of ______.", ["food"], "Paragraph B: 'providing a reliable source of food'."),
      ("Young wolves may travel hundreds of kilometres to find a territory and a ______.", ["partner"], "Paragraph C: 'in search of a territory and a partner'."),
      ("The journey of one young male was followed using a tracking ______.", ["collar"], "Paragraph C: 'fitted with a tracking collar'."),
      ("In several countries there are arguments about limiting wolf numbers through controlled ______.", ["hunting"], "Paragraph F: 'limited by controlled hunting'."),
    ],
  },
  {
    "number": 9,
    "title": "How Bamboo Became a Building Material",
    "paragraphs": [
      ("A", "Bamboo is often described as a tree, but it is actually a giant grass. There are more than 1,400 species, and some grow at astonishing speed: certain types can grow almost a metre in a single day during their main growing season. Unlike trees, which may take decades to reach a useful size, many bamboo species can be harvested after three to five years. When a stem is cut, the plant's root system remains alive and sends up new shoots, so a bamboo forest does not need to be replanted."),
      ("B", "People in Asia, Latin America and Africa have built with bamboo for thousands of years. Traditional houses, bridges and scaffolding made from bamboo are still common in many regions. In Hong Kong, for instance, workers continue to use bamboo scaffolding on high-rise construction sites, tying the poles together with plastic strips. Builders value the material because it is light, flexible and easy to transport, yet surprisingly strong. In relation to its weight, bamboo can resist pulling forces as well as some types of steel."),
      ("C", "Despite these advantages, bamboo was long regarded as a material for poor or temporary buildings. One reason is durability. Untreated bamboo is attractive to insects and fungi, and in humid conditions it can decay within a few years. Another problem is that every stem is different: diameter, wall thickness and strength vary from one pole to the next, which makes it difficult for engineers to calculate how a structure will behave. Building regulations in most countries therefore did not include bamboo, and architects who wanted to use it often struggled to obtain permission."),
      ("D", "Over the past few decades, several developments have changed this picture. Treatments using boron salts, which are relatively safe for people, protect bamboo from insects and greatly extend its life. Equally important has been the invention of engineered bamboo products. In these, the stems are split into strips, dried and pressed together with glue to form boards and beams of standard size and predictable strength, much like plywood made from wood. In 2004, an international standard for designing bamboo structures was published, making it easier for countries to include the material in their building codes."),
      ("E", "Architects have begun to show what bamboo can do. In Indonesia, a school built almost entirely from bamboo has become famous for its curved roofs and open classrooms, and in Colombia bamboo has been used for large public buildings and bridges. These projects attract attention not only for their appearance but also for their environmental credentials. Growing bamboo absorbs carbon dioxide, and producing bamboo beams generally requires far less energy than producing steel or concrete."),
      ("F", "Bamboo is unlikely to replace concrete in tall buildings, and engineered products depend on glues that raise their own environmental questions. Yet for houses, schools and small public buildings, particularly in tropical countries where bamboo grows naturally, it offers a cheap, fast-growing and low-carbon alternative. The challenge now is less technical than cultural: persuading people that a material once associated with poverty can also be modern."),
    ],
    "tfng": [
      ("Bamboo is a type of grass.", "TRUE", "Paragraph A: 'it is actually a giant grass'."),
      ("All bamboo species can be harvested after one year.", "FALSE", "Paragraph A: many species 'can be harvested after three to five years'."),
      ("Bamboo scaffolding is cheaper than metal scaffolding in Hong Kong.", "NOT GIVEN", "Paragraph B says bamboo scaffolding is used in Hong Kong but does not compare its cost."),
      ("In humid conditions, untreated bamboo can decay within a few years.", "TRUE", "Paragraph C: 'in humid conditions it can decay within a few years'."),
      ("The bamboo school in Indonesia was designed by a foreign architect.", "NOT GIVEN", "Paragraph E does not say who designed the school."),
    ],
    "mcq": [
      ("Why did engineers find bamboo difficult to work with?", ["It is too heavy to lift.", "Every stem is different.", "It cannot be cut easily.", "It grows too slowly."], 1, "Paragraph C: 'every stem is different', which makes calculations difficult."),
      ("What is used to protect bamboo from insects?", ["boron salts", "plastic coatings", "glue", "smoke"], 0, "Paragraph D: 'Treatments using boron salts ... protect bamboo from insects'."),
      ("The writer compares engineered bamboo boards to", ["steel", "concrete", "plywood", "glass"], 2, "Paragraph D: 'much like plywood made from wood'."),
      ("When was an international standard for bamboo structures published?", ["1984", "1994", "2004", "2014"], 2, "Paragraph D: 'In 2004, an international standard ... was published'."),
    ],
    "completion_words": "ONE WORD",
    "completion": [
      ("After a stem is cut, the plant's ______ system stays alive.", ["root"], "Paragraph A: 'the plant's root system remains alive'."),
      ("Builders value bamboo because it is light, ______ and easy to transport.", ["flexible"], "Paragraph B: 'light, flexible and easy to transport'."),
      ("Growing bamboo absorbs carbon ______.", ["dioxide"], "Paragraph E: 'Growing bamboo absorbs carbon dioxide'."),
      ("According to the writer, the main challenge for bamboo is now ______ rather than technical.", ["cultural"], "Paragraph F: 'The challenge now is less technical than cultural'."),
    ],
  },
]

# Keyingi to'plamlar alohida fayllarda
from reading_batch2 import TESTS as _BATCH2
from reading_batch3 import TESTS as _BATCH3
from reading_batch4 import TESTS as _BATCH4
from reading_batch5 import TESTS as _BATCH5
TESTS += _BATCH2 + _BATCH3 + _BATCH4 + _BATCH5


def q(s):
    return "'" + s.replace("'", "''") + "'"


def compact(t):
    """Testni import_reading_test() uchun ixcham JSON'ga aylantiradi."""
    return {"n": t["number"], "title": t["title"], "paras": [list(p) for p in t["paragraphs"]],
            "tfng": [list(x) for x in t["tfng"]], "mcq": [list(x) for x in t["mcq"]],
            "words": t["completion_words"], "comp": [list(x) for x in t["completion"]]}


if __name__ == "__main__":
    import sys
    only = {int(x) for x in sys.argv[1:]}  # masalan: python3 build_reading.py 13 17
    print("-- Mocklify: IELTS Reading testlari (generatsiya: build_reading.py). Supabase'da ishga tushiring.")
    for t in TESTS:
        if only and t["number"] not in only:
            continue
        s = json.dumps(compact(t), ensure_ascii=False, separators=(",", ":"))
        print(f"select public.import_reading_test({q(s)}::jsonb);")
