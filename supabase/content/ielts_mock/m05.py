from kit import *

P1 = part(1, "Reporting lost property", "You will hear a woman reporting a lost bag at a railway station's lost property office.",
  {"A": "bm_george", "B": "af_heart"}, {"A": "Officer", "B": "Woman"}, [
  ("A", "Lost property, good morning."),
  ("B", "Hello. I left a bag on a train yesterday, and I'm hoping someone handed it in."),
  ("A", "I'm sorry to hear that. Let me take some details. Which train were you on?"),
  ("B", "The ten fifteen from Manchester. I got off here at about half past eleven."),
  ("A", "And where were you sitting?"),
  ("B", "In the first carriage, near the front. I put the bag on the rack above my seat and completely forgot it."),
  ("A", "It happens a lot. Can you describe the bag?"),
  ("B", "It's a small backpack, dark green, made of canvas. It's got a leather strap on the front, and one of the zips is broken."),
  ("A", "And what was inside?"),
  ("B", "My laptop, which is the main thing, in a grey case. Also a book, a water bottle, and my glasses, in a red case."),
  ("A", "Was there anything with your name on it?"),
  ("B", "Yes, there's a luggage label attached to the handle, with my name and phone number."),
  ("A", "That makes things much easier. Let me check the system. Hmm, nothing has been logged yet, but items from yesterday's trains sometimes take a day or two to reach us. Let me take your details. Your name?"),
  ("B", "Helen Okonjo. O, K, O, N, J, O."),
  ("A", "And a contact number?"),
  ("B", "Oh seven seven three two, five five nine, eight four one."),
  ("A", "And your address, please?"),
  ("B", "Twenty-two Lime Grove, Didsbury."),
  ("A", "Thank you. If it's found, we'll keep it here for up to three months. You'll need to come and collect it in person, and bring some photo ID."),
  ("B", "Is there a charge?"),
  ("A", "There's a small handling fee of three pounds, or five for items worth more than a hundred pounds, which would include a laptop, I'm afraid."),
  ("B", "That's fine. What are your opening hours?"),
  ("A", "We're open Monday to Saturday, from eight until six. We're closed on Sundays."),
  ("B", "Okay. And should I call you, or will you call me?"),
  ("A", "We'll send you a text message as soon as anything matching your description arrives. Your reference number is L-four-seven-two-nine."),
], [form("Lost property report", [
  ("Train: 10.15 from ______", ["Manchester"], "'The ten fifteen from Manchester.'"),
  ("Position: ______ carriage", ["first", "1st"], "'In the first carriage'."),
  ("Bag: dark green backpack made of ______", ["canvas"], "'dark green, made of canvas'."),
  ("Front of bag: a leather ______", ["strap"], "'a leather strap on the front'."),
  ("Laptop in a ______ case", ["grey", "gray"], "'in a grey case'."),
  ("Name and phone number on a luggage ______", ["label"], "'a luggage label attached to the handle'."),
  ("Surname: ______", ["Okonjo"], "Spelled O, K, O, N, J, O."),
  ("Items kept for up to ______ months", ["3", "three"], "'up to three months'."),
  ("Handling fee for this item: £______", ["5", "five"], "Items worth more than £100 cost five pounds."),
  ("Contact method: by ______ message", ["text"], "'We'll send you a text message'."),
])])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 384, "w": 600, "h": 36, "name": "Abbey Lane"}],
  "paths": [{"pts": [[300, 384], [300, 300]]}, {"pts": [[300, 140], [300, 60]]}],
  "areas": [{"label": "Entrance hall", "x": 240, "y": 260, "w": 120, "h": 70}, {"label": "Courtyard", "x": 230, "y": 140, "w": 140, "h": 100},
            {"label": "Rose garden", "x": 20, "y": 20, "w": 180, "h": 100}, {"label": "Lake", "x": 420, "y": 20, "w": 160, "h": 90}],
  "blanks": [{"id": "A", "x": 160, "y": 300, "w": 100, "h": 60}, {"id": "B", "x": 440, "y": 300, "w": 100, "h": 60}, {"id": "C", "x": 150, "y": 190, "w": 80, "h": 60},
             {"id": "D", "x": 450, "y": 190, "w": 80, "h": 60}, {"id": "E", "x": 300, "y": 90, "w": 120, "h": 50}, {"id": "F", "x": 540, "y": 340, "w": 80, "h": 50},
             {"id": "G", "x": 60, "y": 340, "w": 80, "h": 50}],
  "you": [300, 372]}

P2 = part(2, "Ashcombe Manor", "You will hear a guide talking to a group of visitors at a historic house.",
  {"A": "bm_lewis"}, {"A": "Guide"}, [
  ("A", "Good afternoon and welcome to Ashcombe Manor. The house was built in the sixteen-twenties for a wealthy wool merchant, and it stayed in the same family for almost three hundred years. Today it belongs to a charity, which has restored the main rooms to show how the family lived in the early eighteen hundreds."),
  ("A", "Let me explain the layout of the ground floor using the plan in your leaflet. You'll enter through the entrance hall, in the middle at the bottom of the plan. To the left of the entrance hall is the dining room, which still has its original painted ceiling. To the right of the entrance hall is the library. The family collected more than four thousand books, and many of them are still on the shelves."),
  ("A", "Behind the entrance hall is the courtyard. On the left side of the courtyard, you'll find the kitchen, with its huge open fireplace, and opposite it, on the right side of the courtyard, is the music room, where concerts are still held in summer."),
  ("A", "At the top of the plan, beyond the courtyard, is the long gallery, which was used for exercise in bad weather. It has wonderful views over the gardens."),
  ("A", "Now some practical information. Photography is allowed in all rooms except the library, where the light could damage the older books. Please don't touch the furniture; most of it is original and very fragile."),
  ("A", "There are guided tours of the upstairs bedrooms every hour, but numbers are limited to twelve people per tour, so please put your name down at the desk in the entrance hall."),
  ("A", "The tea room is in the old stables, just outside, and it serves cakes made with fruit from the walled garden. And if you have children with you, they might enjoy our new activity trail. They collect a booklet from the shop, find the answers to questions hidden around the house, and receive a small badge at the end."),
  ("A", "Finally, the house closes at five, but the gardens stay open until seven in summer, so there's plenty of time to explore the lake and the rose garden."),
], [lmap("Ashcombe Manor — ground floor", MAP2, "ABCDEFG", [
    ("Dining room", "A", "To the left of the entrance hall."),
    ("Library", "B", "To the right of the entrance hall."),
    ("Kitchen", "C", "On the left side of the courtyard."),
    ("Music room", "D", "On the right side of the courtyard."),
    ("Long gallery", "E", "At the top of the plan, beyond the courtyard."),
  ]),
  mcq([
    ("The house was originally built for", ["a wool merchant", "a member of the royal family", "a famous writer"], 0, "'built ... for a wealthy wool merchant'."),
    ("Why is photography not allowed in the library?", ["The books are valuable.", "Light could damage old books.", "The room is too dark."], 1, "'the light could damage the older books'."),
    ("Visitors who want a tour of the bedrooms should", ["book online", "put their name down at the desk", "wait in the courtyard"], 1, "'please put your name down at the desk in the entrance hall'."),
    ("The cakes in the tea room are made with", ["fruit from the garden", "honey from the estate", "traditional recipes"], 0, "'cakes made with fruit from the walled garden'."),
    ("Children who complete the activity trail receive", ["a free drink", "a badge", "a book"], 1, "'receive a small badge at the end'."),
  ]),
])

P3 = part(3, "A survey of library use", "You will hear two students, Sam and Leila, discussing a survey they carried out on how students use the university library.",
  {"A": "bm_george", "B": "bf_isabella"}, {"A": "Sam", "B": "Leila"}, [
  ("A", "So, Leila, we've got the results of the library survey. Over three hundred responses, which is more than I expected."),
  ("B", "Yes, I think offering the chance to win a free coffee helped. So, what stood out for you?"),
  ("A", "The main thing is that students mostly use the library as a place to study, not to borrow books. Only about a fifth said they'd borrowed a printed book this term."),
  ("B", "That's partly because so many texts are online now. But I was surprised by how many people said they come to the library to work with friends."),
  ("A", "Me too. Group study was the second most common reason. And the group study rooms are always booked."),
  ("B", "Which links to the biggest complaint: not enough space at busy times. Especially before exams."),
  ("A", "I thought the biggest complaint would be the noise, actually."),
  ("B", "It came up, but less than space. And quite a few people complained about the Wi-Fi in the basement."),
  ("A", "Okay. When we present this to the library committee, how should we organise it?"),
  ("B", "I think we should begin with the key statistics, then the complaints, and then our suggestions."),
  ("A", "Fine. Let's go through the suggestions now, then. I've grouped the ideas students gave us."),
  ("B", "Go on."),
  ("A", "The first was opening twenty-four hours. That was the most popular suggestion overall."),
  ("B", "But the library said last year that it would cost too much in staff and security."),
  ("A", "True. Second was creating more group study rooms by converting part of the ground floor."),
  ("B", "I think that's realistic, because the old computer room there isn't used much anymore."),
  ("A", "Third, a booking app for desks. Some students liked it, but others felt it would be unfair to people who don't plan ahead."),
  ("B", "And the fourth was a silent floor, with no phones allowed at all."),
  ("A", "That's actually already the rule on the top floor, but students don't know about it. So it's really a communication problem."),
  ("B", "And finally, more power sockets for laptops."),
  ("A", "That's easy and cheap. I think it should be our top recommendation."),
], [mcq([
    ("Why did the survey get so many responses?", ["Lecturers made it compulsory.", "Students could win a prize.", "It was very short."], 1, "'offering the chance to win a free coffee helped'."),
    ("What was the most common reason for using the library?", ["borrowing books", "a place to study", "using the computers"], 1, "'students mostly use the library as a place to study'."),
    ("What was the biggest complaint?", ["noise", "the Wi-Fi", "lack of space at busy times"], 2, "'the biggest complaint: not enough space at busy times'."),
    ("How do they decide to begin the presentation?", ["with the main statistics", "with students' complaints", "with their recommendations"], 0, "'begin with the key statistics'."),
  ]),
  match("Comments", [("A", "would be too expensive"), ("B", "is likely to be possible"), ("C", "might disadvantage some students"),
                     ("D", "already exists"), ("E", "would be cheap to introduce"), ("F", "is not wanted by most students")], [
    ("24-hour opening", "A", "'it would cost too much in staff and security'."),
    ("more group study rooms", "B", "'I think that's realistic'."),
    ("a desk booking app", "C", "'unfair to people who don't plan ahead'."),
    ("a silent floor", "D", "'That's actually already the rule on the top floor'."),
    ("more power sockets", "E", "'That's easy and cheap.'"),
  ], "What do the students say about each suggestion? Choose FIVE answers from the box and write the correct letter, A–F."),
  mcq([("Which recommendation do the students want to put first?", ["24-hour opening", "more group study rooms", "more power sockets"], 2, "'I think it should be our top recommendation.'")]),
])

P4 = part(4, "How bridges carry loads", "You will hear part of a lecture in an engineering course about bridge design.",
  {"A": "am_michael"}, {"A": "Lecturer"}, [
  ("A", "Good morning. In this introductory lecture on structures, I'd like to look at bridges, because they show very clearly how engineers deal with the forces acting on a structure. Every bridge has to carry its own weight, which we call the dead load, and the weight of the traffic crossing it, the live load. It also has to resist wind, temperature changes and, in some places, earthquakes."),
  ("A", "There are two basic forces involved: compression, which squeezes or pushes material together, and tension, which pulls it apart. Different materials respond to these forces differently. Stone and concrete are very strong in compression but weak in tension, whereas steel performs well under both."),
  ("A", "The simplest type is the beam bridge, essentially a horizontal beam supported at each end. When a load is placed in the middle, the top of the beam is compressed and the bottom is stretched. Beam bridges are cheap and easy to build, but they are only practical for short distances, usually less than about eighty metres, because a longer beam would bend too much under its own weight."),
  ("A", "The arch bridge solves this problem by turning the load into compression. The weight pushes outwards along the curve of the arch to the supports at each end, which are called abutments. Because the arch is always in compression, it can be built from stone, and some Roman arch bridges are still standing after two thousand years."),
  ("A", "For really long distances, engineers use suspension bridges. Here, the deck hangs from vertical cables attached to two main cables, which pass over tall towers and are anchored firmly in the ground at each end. The main cables are in tension, and the towers are in compression. Suspension bridges can span more than two kilometres, but they can be vulnerable to wind. The most famous example is the Tacoma Narrows Bridge in the United States, which twisted violently and collapsed in nineteen forty, just four months after it opened. Engineers learned from this disaster, and modern suspension bridges are tested in wind tunnels before construction."),
  ("A", "A more recent design is the cable-stayed bridge, in which cables run directly from the towers to the deck in a fan or harp pattern. These are cheaper than suspension bridges for medium distances, and they have become very popular since the nineteen seventies, partly because of their elegant appearance."),
  ("A", "Finally, whatever the design, bridges need regular maintenance. Steel must be painted to prevent rust, and joints in the deck allow the bridge to expand in hot weather and contract in cold weather. In the next lecture, we'll look at how computer models are used to predict these effects."),
], [form("Bridge design", [
  ("The weight of the bridge itself is called the ______ load.", ["dead"], "'which we call the dead load'."),
  ("Compression pushes material together; ______ pulls it apart.", ["tension"], "'tension, which pulls it apart'."),
  ("Concrete is weak in tension; ______ performs well under both forces.", ["steel"], "'whereas steel performs well under both'."),
  ("Beam bridges: usually under about ______ metres.", ["80", "eighty"], "'usually less than about eighty metres'."),
  ("Arch bridges carry load to supports called ______.", ["abutments"], "'which are called abutments'."),
  ("Some ______ arch bridges have lasted 2,000 years.", ["Roman"], "'some Roman arch bridges are still standing'."),
  ("Suspension bridge main cables pass over tall ______.", ["towers"], "'which pass over tall towers'."),
  ("Suspension bridges can be badly affected by ______.", ["wind"], "'they can be vulnerable to wind'."),
  ("Modern designs are tested in wind ______.", ["tunnels"], "'tested in wind tunnels'."),
  ("Steel must be painted to prevent ______.", ["rust"], "'painted to prevent rust'."),
], kind="notes", words="ONE WORD AND/OR A NUMBER")])

LISTENING = dict(title="Lost Property, a Historic House, a Library Survey and Bridge Design", parts=[P1, P2, P3, P4])

R1 = passage("A Brief History of Chocolate", [
  ("A", "Chocolate is made from the seeds of the cacao tree, which grows only in hot, humid regions within about twenty degrees of the equator. The tree is native to the rainforests of Central and South America, and archaeologists have found traces of cacao in pottery from Ecuador that is more than five thousand years old. For most of its history, however, chocolate was not eaten as a sweet food but drunk as a bitter, often spicy liquid, and it was closely connected with religion and power. The word 'chocolate' itself probably comes from the language of the Aztecs, although its exact origin is still debated."),
  ("B", "The Maya and later the Aztecs prepared a drink by grinding roasted cacao seeds into a paste and mixing it with water, maize and chilli peppers. The drink was poured from one container to another from a height to create a foam, which was considered the best part. Cacao seeds were so valuable that the Aztecs used them as money: according to one Spanish account, a rabbit could be bought for ten seeds and a turkey for a hundred. Drinking chocolate was largely restricted to rulers, warriors and wealthy merchants, and it was often served at ceremonies and feasts. Cacao was also offered to the gods, and images of the cacao tree appear in carvings and painted books that have survived from the period."),
  ("C", "Europeans first encountered cacao in the early sixteenth century, when Spanish explorers arrived in Mexico. At first they disliked the bitter drink, but they gradually adapted it to their own tastes by adding sugar, cinnamon and vanilla and serving it hot. For almost a century, Spain kept the preparation of chocolate largely to itself, but by the mid-seventeenth century the fashion had spread to Italy, France and England. In London, 'chocolate houses' opened, where wealthy men met to drink chocolate, gamble and discuss politics, and some of these later developed into private clubs that still exist today. Doctors of the time debated whether the new drink was healthy or harmful, and some recommended it as a medicine for stomach complaints and tiredness."),
  ("D", "The growth of the European market had a dark side. As demand rose, plantations were established in the Caribbean and later in West Africa, and much of the work was done by enslaved people. Even after slavery was abolished, forced labour continued on some plantations into the twentieth century. Today, around seventy per cent of the world's cocoa is grown in West Africa, mainly on small family farms, and concerns about low incomes and child labour remain serious problems for the industry."),
  ("E", "Solid chocolate as we know it is a relatively recent invention. In 1828, the Dutch chemist Coenraad van Houten developed a press that could separate cocoa butter, the natural fat in the seeds, from the rest of the material, leaving a powder that mixed easily with water. This made drinking chocolate cheaper and smoother, and it also made it possible to recombine cocoa powder, cocoa butter and sugar in different proportions. In 1847, the British company Fry's produced the first moulded chocolate bar, and in 1875, in Switzerland, Daniel Peter created milk chocolate by adding condensed milk, which had been developed by his neighbour Henri Nestlé."),
  ("F", "Another Swiss manufacturer, Rodolphe Lindt, made a further important improvement in 1879. He invented a machine called a conche, which stirred the chocolate mixture for hours or even days. This process produced a much smoother texture and better flavour, and it is still used today. By the end of the nineteenth century, factories in Europe and the United States were producing chocolate on a large scale, and it had become an affordable treat for ordinary people rather than a luxury for the rich. Companies such as Cadbury in England also became known for building model villages for their workers, with schools, parks and good-quality housing."),
  ("G", "In recent years, chocolate has been the subject of considerable scientific interest. Cocoa contains compounds called flavanols, which some studies have linked to lower blood pressure and improved blood flow. However, much of this research has been funded by chocolate manufacturers, and most commercial chocolate contains far fewer flavanols, and far more sugar and fat, than the extracts used in experiments. Nutritionists therefore warn that chocolate should be seen as an occasional pleasure rather than a health food."),
], [
  tfng([
    ("Cacao trees can grow in most warm countries.", "FALSE", "Paragraph A: only within about twenty degrees of the equator."),
    ("The oldest evidence of cacao use comes from Mexico.", "FALSE", "Paragraph A: pottery from Ecuador."),
    ("The Aztecs valued the foam on top of the drink most.", "TRUE", "Paragraph B: 'considered the best part'."),
    ("Only women were allowed to prepare chocolate drinks for the Aztecs.", "NOT GIVEN", "Paragraph B does not say who prepared it."),
    ("The Spanish liked the taste of chocolate as soon as they tried it.", "FALSE", "Paragraph C: 'At first they disliked the bitter drink'."),
    ("Some London chocolate houses became clubs that still exist.", "TRUE", "Paragraph C."),
  ]),
  matchinfo("ABCDEFG", [
    ("health claims that may be exaggerated", "G", "Research funded by manufacturers; fewer flavanols."),
    ("the use of cacao as a form of currency", "B", "A rabbit for ten seeds."),
    ("an invention that improved the texture of chocolate", "F", "The conche."),
    ("problems faced by cocoa farmers today", "D", "Low incomes and child labour."),
  ]),
  complete([
    ("Van Houten's press separated cocoa ______ from the seeds.", ["butter"], "Paragraph E."),
    ("Daniel Peter used condensed ______ to make a new type of chocolate.", ["milk"], "Paragraph E."),
    ("Some studies link flavanols with lower blood ______.", ["pressure"], "Paragraph G."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("Trees in the City", [
  ("A", "For much of the twentieth century, trees in cities were seen mainly as decoration, pleasant to look at but not essential. Planners often removed them to widen roads or make room for buildings, and in many cities tree cover declined steadily. That view has changed dramatically. Researchers now argue that urban trees provide a wide range of measurable benefits, from cooler streets and cleaner air to better mental health, and many cities have set ambitious targets for planting. Melbourne, for example, aims to increase its tree canopy from 22 to 40 per cent by 2040, and Barcelona and Paris have launched similar programmes."),
  ("B", "The most obvious benefit is cooling. Cities are typically several degrees warmer than the surrounding countryside, because concrete and asphalt absorb heat during the day and release it at night. Trees reduce temperatures in two ways: by providing shade, which prevents surfaces from heating up in the first place, and through transpiration, the process by which water evaporates from their leaves, cooling the air around them. Studies in several cities have found that streets with a full tree canopy can be up to five degrees cooler at midday than streets without trees. As heatwaves become more frequent, this may save lives. Air-conditioning use also falls in buildings shaded by trees, reducing both electricity bills and the emissions produced in generating power."),
  ("C", "Trees also affect air quality, although the picture is more complicated than is sometimes claimed. Leaves capture fine particles of dust and soot, and trees absorb some gaseous pollutants. However, the overall effect on city air is relatively small, and in narrow streets with heavy traffic, a dense canopy can actually trap pollution close to the ground by reducing air flow. Some species also release natural chemicals that contribute to the formation of ozone on hot days. Experts therefore emphasise that choosing the right species and the right location is essential."),
  ("D", "Perhaps the most surprising research concerns health and well-being. In a famous study published in 1984, the psychologist Roger Ulrich examined the records of patients recovering from surgery in a Pennsylvania hospital. Those whose windows looked out onto trees left hospital on average a day earlier, and needed fewer strong painkillers, than similar patients whose windows faced a brick wall. Since then, numerous studies have linked access to green space with lower levels of stress, reduced depression and higher levels of physical activity. One study in Toronto estimated that having ten more trees in a city block improved residents' feelings about their health as much as being seven years younger."),
  ("E", "Trees can bring economic benefits too. Houses on tree-lined streets typically sell for higher prices, and shoppers have been found to spend more time, and more money, in shopping streets with trees. Trees also help to manage rainwater: their roots absorb water and their leaves slow its fall, reducing the risk of flooding when heavy rain overwhelms drains. Some cities have calculated the value of these services, concluding that every dollar spent on planting and maintaining trees returns several dollars in benefits. New York, for example, estimated that its street trees provide benefits worth more than one hundred million dollars a year."),
  ("F", "Nevertheless, urban trees face many challenges. Roots can damage pavements, pipes and foundations, and falling branches can be dangerous, which makes some residents and local authorities reluctant to plant. Trees in cities often have short lives, because they grow in compacted soil with little space for roots and are damaged by vehicles and road salt. A young street tree costs a considerable amount to plant and needs regular watering for its first few years; if this care is neglected, many die before they provide any significant benefits. Climate change adds a further difficulty, since species that thrive in a city today may struggle in the hotter, drier conditions expected in fifty years, when the trees planted now should be reaching maturity."),
  ("G", "There is also an important question of fairness. In many cities, wealthier neighbourhoods have far more trees than poorer ones, which means that the people who are often most vulnerable to heat and poor health receive the fewest benefits. Some cities now direct new planting specifically to areas with the lowest tree cover. Planners also warn of a possible side effect, sometimes called 'green gentrification': when a poor neighbourhood becomes greener and more attractive, rents may rise, forcing out the residents the improvements were meant to help."),
], [
  headings(["A change in attitudes", "How trees lower temperatures", "Benefits that depend on careful planning", "Evidence from hospitals and beyond",
            "Financial and practical advantages", "Difficulties of keeping trees alive", "Unequal distribution of benefits", "Trees as a source of food"], [
    ("B", "ii", "Paragraph B: shade and transpiration."),
    ("C", "iii", "Paragraph C: 'choosing the right species and the right location is essential'."),
    ("D", "iv", "Paragraph D: Ulrich's hospital study and later research."),
    ("E", "v", "Paragraph E: house prices, shopping, flood control."),
    ("F", "vi", "Paragraph F: short lives, compacted soil, care needed."),
    ("G", "vii", "Paragraph G: wealthier neighbourhoods have more trees."),
  ]),
  rmcq([
    ("According to paragraph C, a dense canopy in a busy narrow street may", ["remove most pollution", "keep pollution near the ground", "reduce traffic noise", "increase wind speed"], 1, "'can actually trap pollution close to the ground'."),
    ("In Ulrich's study, patients with a view of trees", ["stayed in hospital longer", "needed fewer strong painkillers", "had more visitors", "had different operations"], 1, "Paragraph D."),
    ("What did the Toronto study suggest?", ["Older people benefit most from trees.", "More trees improved how healthy people felt.", "Trees made people move house.", "Trees increased crime."], 1, "Paragraph D."),
    ("What is 'green gentrification'?", ["planting trees only in rich areas", "rising rents forcing poorer people out", "replacing old trees with new ones", "using trees to raise taxes"], 1, "Paragraph G."),
  ]),
  complete([
    ("Melbourne aims to increase its tree canopy to ______ per cent.", ["40", "forty"], "Paragraph A."),
    ("Trees cool the air through ______, the evaporation of water from leaves.", ["transpiration"], "Paragraph B."),
    ("Trees can reduce the risk of ______ during heavy rain.", ["flooding"], "Paragraph E."),
  ], words="ONE WORD AND/OR A NUMBER"),
])

R3 = passage("Bringing Back Lost Species", [
  ("A", "The idea of bringing extinct animals back to life once belonged to science fiction. Advances in genetics have made it a serious, if controversial, field of research known as de-extinction. In 2009, scientists in Spain briefly succeeded in cloning a bucardo, a type of wild mountain goat that had died out nine years earlier, using cells taken from the last surviving female. The newborn animal lived for only a few minutes, because of a defect in its lungs, but the experiment showed that, in principle, an extinct species could be recreated. The project had begun years earlier, when researchers took skin samples from the last bucardo and froze them in liquid nitrogen shortly before she died."),
  ("B", "Cloning is only possible when living cells have been preserved, which is not the case for most extinct species. For animals that disappeared long ago, scientists are exploring a different approach: editing the genes of a closely related living species so that it develops some of the characteristics of the extinct one. The best-known project of this kind aims to create an elephant with features of the woolly mammoth, such as thick hair and a layer of fat, that would allow it to survive in the Arctic. A company called Colossal Biosciences, which leads the project, announced in 2025 that it had produced mice with woolly coats as a first step."),
  ("C", "Supporters of de-extinction offer several arguments. Some point to ecological benefits. The mammoth project, for instance, is linked to the theory that large grazing animals could help to restore the grasslands that once covered parts of the Arctic. By trampling snow and knocking down trees, they might help to keep the frozen ground beneath, known as permafrost, from melting, and so prevent the release of large amounts of greenhouse gases. Others argue that humans have a moral duty to restore species that were driven to extinction by human activity, such as the passenger pigeon, which was hunted from billions of birds to none in little more than a century."),
  ("D", "Critics raise a range of objections. The most fundamental is that an animal created through gene editing would not truly be the extinct species but a new kind of hybrid. Behaviour also matters: many animals learn crucial skills, such as migration routes or how to find food, from older members of their group, and the first individuals of a revived species would have no one to learn from. In addition, the habitats in which extinct species once lived have often changed or disappeared entirely, raising the question of where the animals would live. There are also welfare concerns: early attempts at cloning have often produced animals with serious health problems, and many embryos fail to develop at all."),
  ("E", "There are also concerns about costs and priorities. The ecologist Joseph Bennett and his colleagues calculated in a 2017 study that spending money on de-extinction could lead to a net loss of biodiversity, because the same funds could protect many more existing species from extinction. Others worry that the promise of de-extinction might create a 'moral hazard', making people less concerned about protecting endangered species if they believe lost animals can simply be brought back later."),
  ("F", "Some scientists take a middle position. They argue that the technologies developed for de-extinction may be most valuable for helping species that are still alive. Genetic techniques could, for example, increase the genetic diversity of small, inbred populations, or make species more resistant to disease. The northern white rhino, of which only two females survive, is the focus of one such effort: scientists have created embryos using eggs from the remaining females and frozen sperm from males that have died, with the aim of implanting them in a related species. If successful, the calves would be carried by southern white rhinos, a closely related species that is still relatively common."),
  ("G", "Whatever one's view, it seems clear that de-extinction raises questions that science alone cannot answer. Decisions about which species to revive, where they should live and who should pay will involve ethics, economics and politics as much as genetics. For now, most conservationists agree that preventing extinction remains far easier, and far cheaper, than reversing it."),
], [
  tfng([
    ("The cloned bucardo survived for several weeks.", "NO", "Paragraph A: 'lived for only a few minutes'."),
    ("Cloning cannot be used for most extinct species.", "YES", "Paragraph B: living cells have not been preserved for most."),
    ("The passenger pigeon became extinct because of disease.", "NO", "Paragraph C: it was hunted to extinction."),
    ("Revived animals might lack important learned behaviour.", "YES", "Paragraph D."),
    ("A first step in the mammoth project involved giving mice woolly coats.", "YES", "Paragraph B: 'it had produced mice with woolly coats as a first step'."),
  ], yn=True),
  features("List of People and Organisations", [("A", "Colossal Biosciences"), ("B", "Joseph Bennett and colleagues"), ("C", "scientists in Spain")], [
    ("calculated that de-extinction might reduce overall biodiversity", "B", "Paragraph E."),
    ("briefly recreated an extinct animal through cloning", "C", "Paragraph A."),
    ("is working on an elephant adapted to cold conditions", "A", "Paragraph B."),
  ], "Match each statement with the correct person or organisation, A, B or C."),
  rmcq([
    ("How might mammoth-like animals help the Arctic?", ["by eating invasive plants", "by protecting the permafrost", "by attracting tourists", "by replacing reindeer"], 1, "Paragraph C."),
    ("What is meant by a 'moral hazard' in paragraph E?", ["a danger to scientists", "less effort to protect endangered species", "illegal research", "a risk of disease"], 1, "People may care less about protecting species."),
    ("What does the writer say about the northern white rhino project?", ["It uses cloning of living animals.", "It shows de-extinction methods can help living species.", "It has already produced a calf.", "It has been stopped."], 1, "Paragraph F."),
  ]),
  complete([
    ("A revived species created by gene editing may really be a new ______.", ["hybrid"], "Paragraph D."),
    ("Small populations often suffer from a lack of genetic ______.", ["diversity"], "Paragraph F."),
    ("Most conservationists believe preventing extinction is easier and ______ than reversing it.", ["cheaper"], "Paragraph G."),
  ], words="ONE WORD ONLY"),
])

READING = dict(title="A History of Chocolate · Trees in the City · Bringing Back Lost Species", passages=[R1, R2, R3])

WRITING = dict(title="Recycling Glass and Living Abroad",
  t1={"prompt": "The diagram below shows how glass bottles are recycled.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "process", "title": "Recycling glass bottles", "cycle": True, "steps": [
        "Bottles collected from recycling bins", "Transported to a sorting centre", "Sorted by colour by hand and machine", "Washed to remove labels",
        "Crushed into small pieces called cullet", "Melted with sand in a furnace at 1,500°C", "Shaped into new bottles in moulds", "Filled and delivered to shops"]}},
  t2={"prompt": "More and more people are choosing to live and work in a country other than their own.\n\nDo the advantages of this trend outweigh the disadvantages?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Technology in Daily Life",
  p1={"topic": "technology", "qs": ["How often do you use a computer?", "What do you use your mobile phone for most?",
       "Is there any technology you find difficult to use?", "Did you use technology much when you were a child?"]},
  p2={"card": "Describe a piece of technology that you find very useful.",
      "bullets": ["what it is", "when you started using it", "how often you use it"], "explain": "and explain why it is so useful to you."},
  p3={"topic": "technology and society", "qs": ["How has technology changed the way people communicate?", "Do you think people depend too much on technology?",
       "Should children be allowed to have smartphones?", "What new technology do you think will be important in the future?"]})

MOCK = mock(5, LISTENING, READING, WRITING, SPEAKING)
