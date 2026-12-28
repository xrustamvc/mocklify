from kit import *

P1 = part(1, "Booking a community hall", "You will hear a woman phoning to book a community hall for a party.",
  {"A": "bm_lewis", "B": "bf_emma"}, {"A": "Hall manager", "B": "Caller"}, [
  ("A", "Westgate Community Hall, Dave speaking."),
  ("B", "Hi, I'm hoping to book the hall for my parents' fortieth wedding anniversary party."),
  ("A", "Congratulations to them. When were you thinking?"),
  ("B", "Saturday the twelfth of October, in the evening."),
  ("A", "Let me look. The main hall is free that evening. It holds up to a hundred and twenty people. How many guests are you expecting?"),
  ("B", "Around eighty."),
  ("A", "That's fine. We also have a smaller room, but it only holds forty, so the main hall would be better."),
  ("B", "What does it cost?"),
  ("A", "On Saturday evenings it's thirty-five pounds an hour, with a minimum of four hours. Most parties book from six until midnight, which would be two hundred and ten pounds."),
  ("B", "Okay. Is there a kitchen?"),
  ("A", "Yes, there's a fully equipped kitchen with two ovens and a large fridge. You're welcome to bring your own caterers. We don't provide food ourselves."),
  ("B", "And can we play music?"),
  ("A", "Yes, but the music must be turned down after eleven, because there are houses nearby. There's a sound system you can use for an extra fifteen pounds."),
  ("B", "That's useful. What about tables and chairs?"),
  ("A", "They're included. We have round tables that seat eight. You'd need to set them up yourselves, I'm afraid, and put them away at the end."),
  ("B", "Fine. Can we decorate the hall?"),
  ("A", "Yes, but please don't use anything that could damage the walls. Sticky tape is okay, but no nails or pins. And candles aren't allowed, for safety reasons."),
  ("B", "Understood. Is there parking?"),
  ("A", "There's a car park behind the hall with space for about thirty cars. If you need more, the supermarket next door lets people park there after eight in the evening."),
  ("B", "Great. How do I book?"),
  ("A", "I'll need your name and a deposit of fifty pounds, which we return after the event if everything's left clean and undamaged."),
  ("B", "My name's Laura Pemberton."),
  ("A", "P, E, M, B, E, R, T, O, N?"),
  ("B", "That's right."),
  ("A", "Lovely. And one more thing: you'll need to collect the keys from the library on the Friday before. The hall office is closed at weekends."),
], [form("Westgate Community Hall — booking", [
  ("Event: 40th wedding ______ party", ["anniversary"], "'my parents' fortieth wedding anniversary party'."),
  ("Date: Saturday ______ October", ["12th", "12", "twelfth"], "'Saturday the twelfth of October'."),
  ("Number of guests: about ______", ["80", "eighty"], "'Around eighty.'"),
  ("Hire cost: £______ per hour (minimum 4 hours)", ["35", "thirty-five"], "'thirty-five pounds an hour'."),
  ("Kitchen: two ovens and a large ______", ["fridge"], "'two ovens and a large fridge'."),
  ("Music must be quieter after ______ pm", ["11", "eleven"], "'turned down after eleven'."),
  ("Sound system: extra £______", ["15", "fifteen"], "'for an extra fifteen pounds'."),
  ("Not allowed: nails, pins and ______", ["candles"], "'candles aren't allowed'."),
  ("Extra parking at the ______ after 8 pm", ["supermarket"], "'the supermarket next door lets people park there after eight'."),
  ("Keys collected from the ______ on Friday", ["library"], "'collect the keys from the library on the Friday before'."),
])])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 384, "w": 600, "h": 36, "name": "Hill Road"}],
  "paths": [{"pts": [[80, 384], [80, 80], [520, 80], [520, 340]]}, {"pts": [[80, 230], [520, 230]]}],
  "areas": [{"label": "Entrance", "x": 40, "y": 350, "w": 80, "h": 30}, {"label": "Lake", "x": 220, "y": 270, "w": 180, "h": 90},
            {"label": "Woods", "x": 200, "y": 110, "w": 220, "h": 90}, {"label": "Café", "x": 470, "y": 345, "w": 100, "h": 32}],
  "blanks": [{"id": "A", "x": 140, "y": 300}, {"id": "B", "x": 30, "y": 160}, {"id": "C", "x": 140, "y": 40}, {"id": "D", "x": 300, "y": 40},
             {"id": "E", "x": 570, "y": 160}, {"id": "F", "x": 450, "y": 300}, {"id": "G", "x": 160, "y": 170}, {"id": "H", "x": 460, "y": 160}],
  "you": [80, 340]}

P2 = part(2, "Hilltop Sculpture Park", "You will hear an information officer describing a sculpture park to visitors.",
  {"A": "bf_isabella"}, {"A": "Officer"}, [
  ("A", "Good morning and welcome to Hilltop Sculpture Park. There are more than sixty works of art here, spread across forty hectares, so let me help you plan your visit using the map."),
  ("A", "You're at the entrance, in the bottom left-hand corner. The main path goes straight up the western side of the park. Just a short way along, on your right, you'll see a large stone figure called The Watcher. It was the first sculpture placed in the park, in nineteen seventy-seven."),
  ("A", "Further up the same path, before you reach the top, there's a bronze horse on the left, between the path and the park boundary. Children love it, but please don't climb on it."),
  ("A", "At the top, the path turns right and runs along the northern edge of the park. Halfway along, on your left, outside the woods, is a tall steel tower called Signal. If you look up, you'll see that it moves gently in the wind."),
  ("A", "When the path reaches the far eastern side, it turns south. On the left of that path, near the eastern boundary, is a group of figures made of glass, which catch the light beautifully in the late afternoon."),
  ("A", "There's also a cross path through the middle of the park, which links the western and eastern paths. Near the eastern end of the cross path, just south of it and close to the lake, you'll find a sculpture made entirely of recycled materials, called Second Life."),
  ("A", "Now some practical points. The park is open every day except Christmas Day. Entry to the park is free, but there's a charge for the indoor gallery next to the café, which shows temporary exhibitions. The current exhibition is of works by young artists from local schools."),
  ("A", "The paths can be muddy after rain, so sensible shoes are recommended. Wheelchairs can be borrowed from the entrance free of charge, and the cross path is fully accessible. Dogs are welcome, but must be kept on a lead near the lake to protect nesting birds. And if you'd like to know more about the sculptures, there's a free audio guide you can download to your phone using the code on your map."),
], [lmap("Hilltop Sculpture Park", MAP2, "ABCDEFGH", [
    ("The Watcher (stone figure)", "A", "A short way along the main path, on the right."),
    ("Bronze horse", "B", "Further up, on the left, between the path and the boundary."),
    ("Signal (steel tower)", "D", "Halfway along the northern path, on the left, outside the woods."),
    ("Glass figures", "E", "On the left of the eastern path, near the eastern boundary."),
    ("Second Life (recycled materials)", "F", "Near the east end of the cross path, south of it, close to the lake."),
  ]),
  mcq([
    ("The Watcher is notable because it was", ["the largest sculpture", "the first sculpture in the park", "made by a local artist"], 1, "'It was the first sculpture placed in the park'."),
    ("Visitors must pay to enter", ["the park", "the indoor gallery", "the woods"], 1, "'there's a charge for the indoor gallery'."),
    ("The current exhibition shows work by", ["famous sculptors", "young local artists", "international photographers"], 1, "'works by young artists from local schools'."),
    ("Which path is fully accessible for wheelchairs?", ["the western path", "the northern path", "the cross path"], 2, "'the cross path is fully accessible'."),
    ("Dogs must be kept on a lead near the lake because", ["of nesting birds", "the water is deep", "of other visitors"], 0, "'to protect nesting birds'."),
  ]),
])

P3 = part(3, "Children's television and language", "You will hear two students, Kiran and Sophie, discussing research for an essay on children's television and language development.",
  {"A": "am_adam", "B": "bf_emma"}, {"A": "Kiran", "B": "Sophie"}, [
  ("A", "Sophie, have you found much for the essay on television and children's language?"),
  ("B", "Quite a lot, actually. The first thing I noticed is that age seems to make a huge difference. Most studies find that very young children, under about two, learn very little vocabulary from screens."),
  ("A", "Why's that?"),
  ("B", "The main explanation is that babies learn words through interaction. When a parent names something, they look at it, point and respond to the child. A screen can't do that."),
  ("A", "But older children do learn from TV?"),
  ("B", "From some programmes, yes. Educational programmes designed for three- to five-year-olds seem to help, especially when characters pause and invite children to answer."),
  ("A", "Interesting. And what about the amount of time? I read that more than two hours a day has negative effects."),
  ("B", "Some studies say that, but the evidence is mixed. A lot depends on what else the child would be doing. If TV replaces conversation or reading, that's a problem. If it replaces something else, it may not matter much."),
  ("A", "That makes sense. So for our essay, maybe the main argument should be that content and context matter more than screen time itself."),
  ("B", "Agreed. Now, I've been looking at the studies we might cite. Shall I go through them?"),
  ("A", "Please."),
  ("B", "The Linebarger study looked at specific programmes and found that some improved vocabulary while others actually reduced it, depending on how much the characters spoke directly to the audience."),
  ("A", "So the design of the programme matters. Good."),
  ("B", "Then there's the Christakis study. It's very well known, but it was based on parents' reports rather than direct observation, so we should be a bit careful with it."),
  ("A", "What about the Kuhl experiment, with the babies and the foreign language?"),
  ("B", "That's a great one. Babies who heard Mandarin from a live person learned to recognise its sounds, while babies who heard the same speaker on video learned nothing. It strongly supports the interaction argument."),
  ("A", "And the newer one about tablets?"),
  ("B", "The Roseberry study. They found that video chat, where the adult responds in real time, worked almost as well as face-to-face. That's important, because it shows it's interaction, not the screen itself, that matters."),
  ("A", "And the last one, the large survey from Canada?"),
  ("B", "It had a huge sample, more than eight hundred families, but it only found a link between screen time and language delay. It couldn't show which caused which."),
], [mcq([
    ("Why do children under two learn little vocabulary from screens?", ["Programmes are too fast.", "Screens cannot interact with them.", "They cannot see the screen clearly."], 1, "'babies learn words through interaction'."),
    ("Which programmes seem to help older children?", ["ones with a lot of music", "ones where characters invite answers", "cartoons with no speech"], 1, "'when characters pause and invite children to answer'."),
    ("What does Sophie say about the two-hour limit?", ["It is supported by all studies.", "The evidence is not clear.", "It should be one hour."], 1, "'the evidence is mixed'."),
    ("The students agree that their essay should argue that", ["television should be banned for young children", "content and context are more important than time", "parents should watch with children"], 1, "'content and context matter more than screen time itself'."),
  ]),
  match("Comments", [("A", "used a method that may be unreliable"), ("B", "showed that live contact is important"), ("C", "found differences between programmes"),
                     ("D", "could not show cause and effect"), ("E", "showed that screens can work if the adult responds"), ("F", "focused on older teenagers")], [
    ("Linebarger", "C", "'some improved vocabulary while others actually reduced it'."),
    ("Christakis", "A", "'based on parents' reports rather than direct observation'."),
    ("Kuhl", "B", "Live speaker versus video."),
    ("Roseberry", "E", "'video chat, where the adult responds in real time, worked almost as well'."),
    ("Canadian survey", "D", "'It couldn't show which caused which.'"),
  ], "What do the students say about each study? Choose FIVE answers from the box and write the correct letter, A–F."),
  mcq([("Why is the Roseberry study important for the students?", ["It had the largest sample.", "It shows interaction matters more than the screen.", "It was carried out in schools."], 1, "'it's interaction, not the screen itself, that matters'.")]),
])

P4 = part(4, "Science in Antarctica", "You will hear part of a lecture about scientific research in Antarctica.",
  {"A": "bm_george"}, {"A": "Lecturer"}, [
  ("A", "This morning I want to talk about Antarctica, the coldest, driest and windiest continent on Earth, and why it has become one of the most important places in the world for scientific research."),
  ("A", "Antarctica has no permanent human population. Around a thousand people live there in winter, rising to about four or five thousand in summer, almost all of them scientists and support staff at research stations operated by around thirty countries. Under the Antarctic Treaty, signed in nineteen fifty-nine, the continent is reserved for peaceful purposes and scientific cooperation. Military activity and mining are banned."),
  ("A", "One of the most valuable things Antarctica offers is ice. The ice sheet is up to four kilometres thick in places, and it was formed from snow that fell over hundreds of thousands of years. As the snow was compressed into ice, tiny bubbles of air were trapped inside. By drilling ice cores, long cylinders of ice, scientists can analyse this ancient air and reconstruct the Earth's climate going back around eight hundred thousand years. These records show a very close link between carbon dioxide levels and temperature."),
  ("A", "Antarctica was also where one of the most important environmental discoveries of the twentieth century was made. In nineteen eighty-five, British scientists reported a dramatic thinning of the ozone layer over the continent each spring, the so-called ozone hole. It was caused by chemicals called CFCs, used in fridges and aerosol sprays. The discovery led to an international agreement, the Montreal Protocol, which banned these chemicals, and the ozone layer is now slowly recovering."),
  ("A", "The continent is also an excellent place for astronomy. The air is extremely dry and still, and in winter there are months of continuous darkness, which provide ideal conditions for observing the sky. At the South Pole, a huge detector buried in the ice, called IceCube, is used to detect neutrinos, tiny particles that travel from distant parts of the universe."),
  ("A", "Of course, living and working there is extremely challenging. In winter, temperatures at some inland stations fall below minus seventy degrees, and stations are completely cut off for months, since planes cannot land in such conditions. Psychologists study the crews of these stations, because their isolation is similar to what astronauts might experience on a long mission to Mars."),
  ("A", "Finally, Antarctica is changing. Parts of the ice sheet, especially in West Antarctica, are losing ice faster than they were a few decades ago, and if large sections were to melt, sea levels around the world would rise significantly. Monitoring these changes is now one of the main priorities of Antarctic research."),
], [form("Science in Antarctica", [
  ("About ______ people live in Antarctica in winter.", ["1,000", "1000", "a thousand", "one thousand"], "'Around a thousand people live there in winter'."),
  ("The Antarctic Treaty bans military activity and ______.", ["mining"], "'Military activity and mining are banned.'"),
  ("Ice cores contain trapped bubbles of ______.", ["air"], "'tiny bubbles of air were trapped inside'."),
  ("Records show a close link between carbon dioxide and ______.", ["temperature"], "'a very close link between carbon dioxide levels and temperature'."),
  ("The ozone hole was caused by chemicals called ______.", ["CFCs"], "'chemicals called CFCs'."),
  ("These chemicals were used in fridges and ______ sprays.", ["aerosol"], "'used in fridges and aerosol sprays'."),
  ("Astronomers benefit from dry, still air and months of ______.", ["darkness"], "'months of continuous darkness'."),
  ("IceCube detects tiny particles called ______.", ["neutrinos"], "'to detect neutrinos'."),
  ("Station crews are studied because their isolation is like a mission to ______.", ["Mars"], "'a long mission to Mars'."),
  ("If large sections of ice melted, sea ______ would rise.", ["levels"], "'sea levels around the world would rise'."),
], kind="notes", words="ONE WORD AND/OR A NUMBER")])

LISTENING = dict(title="A Community Hall, a Sculpture Park, Children's TV and Antarctica", parts=[P1, P2, P3, P4])

R1 = passage("The Birth of Paper Money", [
  ("A", "For most of history, money meant metal: coins of gold, silver, copper or bronze, whose value depended largely on the metal they contained. The idea that a piece of paper could be accepted in exchange for goods, even though the paper itself was almost worthless, was a revolutionary one. It first took hold in China, more than a thousand years ago, and it took several centuries for Europeans to adopt it. Its history is a story not only of convenience but also of trust, since paper money works only as long as people believe that others will accept it."),
  ("B", "The origins of paper money lie in the practical difficulties of trade. In the ninth century, during the Tang dynasty, Chinese merchants who travelled long distances found it dangerous and inconvenient to carry large quantities of heavy copper coins. Instead, they began to deposit their coins with trusted agents and receive written receipts, which could be exchanged for coins in another city. These receipts were known as 'flying cash', because they allowed money to travel without being physically moved. The government soon became involved, allowing merchants to deposit coins at official offices in the capital and collect them in the provinces, which also helped the state to move tax revenue around the empire."),
  ("C", "In the early eleventh century, a group of merchants in the province of Sichuan, where the local currency consisted of particularly heavy iron coins, began to issue printed notes that could be used directly in trade. After some of these merchants went bankrupt and could not honour their notes, the government of the Song dynasty took over the system in 1023 and began issuing official paper money. This is generally regarded as the world's first government-issued paper currency. The notes were printed using woodblocks, sometimes in several colours, and included complex designs and warnings against forgery, which was punishable by death. Notes were also issued for limited periods, after which they had to be exchanged for new ones, a measure intended to prevent them from wearing out and to make forgery more difficult."),
  ("D", "Paper money brought great advantages. It was light, easy to transport and could be produced in large quantities, which helped trade to expand. But it also created a new temptation. Governments soon discovered that they could pay for wars and other expenses simply by printing more notes. When too much money was printed, its value fell, and prices rose sharply. During the later Song dynasty and under the Mongol Yuan dynasty that followed, repeated over-printing led to severe inflation, and by the fifteenth century, the Ming dynasty had largely abandoned paper money in favour of silver."),
  ("E", "Europeans first learned of paper money through travellers' accounts. The Venetian merchant Marco Polo, who claimed to have spent many years in China in the late thirteenth century, described with amazement how the emperor's notes were accepted throughout his lands, writing that people were as happy to receive them as gold. Many of his readers in Europe found the idea difficult to believe. Some historians have even questioned whether Polo really travelled as far as he claimed, although his detailed description of paper money is generally considered accurate."),
  ("F", "In Europe, paper money developed from different roots. Goldsmiths and banks in cities such as London and Amsterdam stored valuables for their customers and issued receipts, which gradually came to be used in payments. The first true banknotes in Europe were issued in Sweden in 1661 by the Stockholm Banco, partly because the country's copper coins were so large and heavy that some weighed several kilograms. Like many early experiments, it ended in failure when the bank issued more notes than it could support."),
  ("G", "Over the following centuries, central banks such as the Bank of England gained the right to issue notes, and paper money became the normal form of currency throughout the world. For a long time, notes could in principle be exchanged for a fixed amount of gold, but this link was gradually abandoned during the twentieth century. Today, the value of money rests entirely on trust in the institutions that issue it, and paper money is itself giving way to electronic payments, raising the question of whether it will eventually disappear altogether."),
], [
  tfng([
    ("Paper money was used in Europe before it was used in China.", "FALSE", "Paragraph A: it first took hold in China."),
    ("'Flying cash' allowed merchants to avoid carrying coins.", "TRUE", "Paragraph B."),
    ("Sichuan's local coins were made of iron.", "TRUE", "Paragraph C."),
    ("The Song government's notes were printed in black ink only.", "FALSE", "Paragraph C: 'sometimes in several colours'."),
    ("Marco Polo brought samples of Chinese notes back to Venice.", "NOT GIVEN", "Paragraph E only says he described them."),
  ]),
  matchinfo("ABCDEFG", [
    ("the reason one European country introduced banknotes", "F", "Sweden's heavy copper coins."),
    ("the problem of printing too much money", "D", "Over-printing led to inflation."),
    ("the current basis of money's value", "G", "Trust in institutions."),
    ("a reaction of disbelief", "E", "Readers found it difficult to believe."),
  ]),
  complete([
    ("Song dynasty notes were printed using ______.", ["woodblocks"], "Paragraph C."),
    ("Forgery of notes was punished by ______.", ["death"], "Paragraph C."),
    ("The Ming dynasty switched from paper money to ______.", ["silver"], "Paragraph D."),
    ("In Europe, ______ stored valuables and issued receipts.", ["goldsmiths"], "Paragraph F."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("Lessons from the Ant Colony", [
  ("A", "An ant colony can contain millions of individuals, yet there is no one in charge. The queen, despite her title, does not give orders; her role is simply to lay eggs. Each worker ant follows simple rules based on local information, such as the chemicals left by other ants and the rate at which it meets them. From these individual actions, remarkably sophisticated collective behaviour emerges: colonies build complex nests, find the shortest route to food, divide labour efficiently and respond quickly to changes in their environment. Scientists call this phenomenon 'swarm intelligence'. Similar behaviour can be seen in bee colonies, flocks of birds and shoals of fish, where groups appear to act as a single organism even though each animal is responding only to its neighbours."),
  ("B", "The most studied example is foraging. When an ant finds food, it returns to the nest leaving a trail of chemicals called pheromones. Other ants are attracted to the trail and, if they also find food, reinforce it with their own pheromones. Because pheromones evaporate over time, a long route loses its scent faster than a short one, which is travelled more often. As a result, the colony gradually concentrates on the shortest path without any individual ant comparing different routes. Experiments in which colonies were offered two bridges of different lengths leading to the same food source have confirmed this: within a short time, most ants are using the shorter bridge."),
  ("C", "The biologist Deborah Gordon, who studied harvester ants in the Arizona desert for more than thirty years, discovered another simple mechanism. Foragers leave the nest only when they encounter enough returning foragers carrying food. If food is plentiful, ants return quickly, the rate of encounters is high and more ants go out. If food is scarce or conditions are dangerous, fewer ants return, and activity slows. In this way, the colony regulates its activity according to the availability of food, without any ant knowing how much food there is in total."),
  ("D", "These insights have proved useful far beyond biology. In the 1990s, the computer scientist Marco Dorigo developed 'ant colony optimisation', a method in which virtual ants search for solutions to complex problems by laying and following digital pheromone trails. The approach has been used to plan delivery routes, schedule factory production and direct data through telecommunications networks. Gordon herself has pointed out that the way harvester ants regulate foraging closely resembles the way the internet controls the flow of data, a system designed by engineers who had never studied ants."),
  ("E", "Swarm principles are also being applied to robotics. Researchers at Harvard University created a group of more than a thousand tiny, simple robots, known as Kilobots, which could arrange themselves into shapes such as stars and letters by following basic rules and communicating only with their immediate neighbours. Such swarms could one day be used for tasks such as searching collapsed buildings after earthquakes or monitoring the environment, where large numbers of cheap, simple machines might be more robust than a few expensive, complex ones: if one robot fails, the others can continue. Similar ideas are being tested with groups of flying drones, which can coordinate their movements to search large areas or create light displays in the night sky."),
  ("F", "Ant colonies are not perfect, however. Some species of army ants are vulnerable to a strange failure known as an 'ant mill'. If a group of ants loses contact with the main trail, they may begin following each other's pheromones in a circle, going round and round until they die of exhaustion. The same simple rules that usually produce efficient behaviour can, in unusual circumstances, lead to disaster."),
  ("G", "Some management writers have suggested that human organisations could learn from ants by giving more autonomy to individuals and relying less on central control. Biologists tend to be cautious about such comparisons. Ants within a colony are closely related and share the same interests, whereas human employees have individual goals that may conflict. Nonetheless, the study of ant colonies continues to challenge the assumption that complex organisation always requires a leader."),
], [
  headings(["Following the scent", "Regulating activity through meetings", "Applications in computing", "Machines that work together",
            "When simple rules go wrong", "Can businesses learn from ants?", "The role of the queen in decision-making", "Order without a leader"], [
    ("A", "viii", "Paragraph A: no one in charge; swarm intelligence."),
    ("B", "i", "Paragraph B: pheromone trails."),
    ("C", "ii", "Paragraph C: encounter rates."),
    ("D", "iii", "Paragraph D: ant colony optimisation, internet."),
    ("E", "iv", "Paragraph E: Kilobots."),
    ("F", "v", "Paragraph F: ant mills."),
    ("G", "vi", "Paragraph G: management writers."),
  ]),
  rmcq([
    ("According to paragraph B, ants find the shortest route because", ["they compare routes", "short trails keep their scent longer", "the queen guides them", "they can see the food"], 1, "Long routes lose scent faster; short ones are reinforced."),
    ("In Gordon's research, foragers leave the nest when they", ["smell food", "meet enough returning ants with food", "are told by the queen", "see the sun rise"], 1, "Paragraph C."),
    ("What did Gordon notice about the internet?", ["It was designed using ant research.", "It regulates data in a similar way to ants.", "It is less efficient than an ant colony.", "It cannot handle large amounts of data."], 1, "Paragraph D."),
  ]),
  complete([
    ("Ants leave chemical trails called ______.", ["pheromones"], "Paragraph B."),
    ("Dorigo's method uses virtual ants and digital ______.", ["trails", "pheromone trails"], "Paragraph D."),
    ("Kilobots communicated only with their immediate ______.", ["neighbours", "neighbors"], "Paragraph E."),
  ], words="NO MORE THAN TWO WORDS"),
])

R3 = passage("Rethinking the Office", [
  ("A", "For most of the twentieth century, the office was where white-collar work happened. Employees travelled there every morning, worked at assigned desks and went home in the evening. The pandemic that began in 2020 disrupted this pattern almost overnight, as millions of people were sent home to work. Several years later, the office has not disappeared, but its role is being fundamentally reconsidered, and the debate about what it is for has become one of the most important questions facing employers. The stakes are high, since office buildings represent an enormous investment, and decisions about where people work affect everything from city transport systems to the housing market."),
  ("B", "Many workers discovered that they liked working from home. Surveys consistently show that employees value the time saved by not commuting, which for some had amounted to two hours or more a day, as well as greater flexibility to manage family responsibilities. Some studies also found that productivity remained stable or even rose, particularly for tasks requiring concentration, since home workers faced fewer interruptions. Others reported the opposite, noting that some employees struggled with poor internet connections, crowded homes or the difficulty of separating work from family life. As a result, a large proportion of office workers now say they would consider changing jobs if they were required to return full-time."),
  ("C", "Employers, however, have raised concerns. Some managers worry that it is harder to supervise remote staff, although critics argue that this reflects a lack of trust rather than a genuine problem. More persuasive is the evidence that remote work can weaken collaboration and the exchange of ideas. A large study of employees at Microsoft found that when staff worked remotely, their communication networks became more static and isolated, with fewer connections between different teams. Informal conversations, the kind that happen by chance in corridors or kitchens, are difficult to replicate online."),
  ("D", "There is also concern about younger employees. People early in their careers may learn a great deal simply by observing experienced colleagues and receiving informal advice. One study of software engineers found that those who sat near their teammates received significantly more feedback on their work, especially junior and female engineers, although they also completed slightly less of their own work as a result. Without these opportunities, some fear that new employees may develop more slowly and feel less connected to their organisation. Some companies have responded by asking new employees to spend more days in the office during their first months, when the benefits of learning from others are greatest."),
  ("E", "Many organisations have settled on a hybrid model, in which employees spend some days in the office and others at home. But hybrid working raises its own difficulties. If team members come in on different days, the office may be half empty, defeating the purpose of being there. Some companies have therefore introduced 'anchor days', when entire teams are expected to be present. Others have redesigned their offices, replacing rows of desks with meeting rooms, social spaces and areas for group work, on the assumption that individual tasks can be done at home."),
  ("F", "These changes have wider consequences. In many city centres, office occupancy remains well below pre-pandemic levels, and businesses that depended on office workers, such as cafés, sandwich shops and dry cleaners, have suffered. Some cities are exploring the conversion of empty office buildings into housing, although this is often technically difficult and expensive because of differences in the layout and plumbing requirements of the two types of building."),
  ("G", "It may be some time before a new balance is reached. What seems clear is that the office is no longer simply a place where work is done, but a tool to be used for particular purposes, such as collaboration, training and building relationships. The organisations most likely to succeed will be those that think carefully about which activities genuinely benefit from people being together, rather than assuming that the old model, or a completely remote one, will suit everyone."),
], [
  tfng([
    ("Commuting time was one of the main things workers valued saving.", "YES", "Paragraph B."),
    ("All studies found that productivity fell when people worked at home.", "NO", "Paragraph B: some found it stable or rising."),
    ("The writer thinks managers' worries about supervision may reflect a lack of trust.", "NOT GIVEN", "Paragraph C attributes this view to critics, not the writer."),
    ("The Microsoft study found remote work reduced connections between teams.", "YES", "Paragraph C."),
    ("Converting offices into homes is usually simple and cheap.", "NO", "Paragraph F: often difficult and expensive."),
  ], yn=True),
  rmcq([
    ("The study of software engineers found that sitting near teammates", ["increased their own output", "led to more feedback", "made them less satisfied", "had no effect"], 1, "Paragraph D."),
    ("What problem of hybrid working is described in paragraph E?", ["Offices may be half empty.", "Employees work longer hours.", "Technology costs rise.", "Teams become too large."], 0, "Paragraph E."),
    ("What are 'anchor days'?", ["days when offices are closed", "days when whole teams are in the office", "days for training new staff", "days without meetings"], 1, "Paragraph E."),
    ("Who has been affected by lower office occupancy?", ["housing developers", "businesses serving office workers", "software engineers", "train companies only"], 1, "Paragraph F."),
  ]),
  complete([
    ("Home workers face fewer ______, helping concentration.", ["interruptions"], "Paragraph B."),
    ("______ conversations are hard to recreate online.", ["Informal"], "Paragraph C."),
    ("Some companies have replaced desks with social spaces and meeting ______.", ["rooms"], "Paragraph E."),
    ("Converting offices is hard because of differences in layout and ______.", ["plumbing"], "Paragraph F."),
    ("The writer describes the office as a ______ to be used for particular purposes.", ["tool"], "Paragraph G."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="The Birth of Paper Money · Lessons from the Ant Colony · Rethinking the Office", passages=[R1, R2, R3])

WRITING = dict(title="Online Shopping and Advertising to Children",
  t1={"prompt": "The bar chart below shows the percentage of people in different age groups who bought goods online at least once a month in one country in 2015 and 2025.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "bar", "title": "People shopping online at least monthly (%)", "unit": "%", "categories": ["16–24", "25–34", "35–44", "45–54", "55–64", "65+"],
                "series": [{"name": "2015", "values": [62, 68, 55, 40, 24, 9]}, {"name": "2025", "values": [81, 88, 84, 72, 58, 37]}]}},
  t2={"prompt": "Some people think that advertising aimed at children should be banned completely.\n\nTo what extent do you agree or disagree?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Shopping",
  p1={"topic": "shopping", "qs": ["Do you enjoy shopping?", "Where do you usually buy clothes?",
       "Do you prefer shopping online or in shops?", "Has the way you shop changed in recent years?"]},
  p2={"card": "Describe something you bought that you were very happy with.",
      "bullets": ["what it was", "where you bought it", "why you decided to buy it"], "explain": "and explain why you were so happy with it."},
  p3={"topic": "consumer society", "qs": ["Why do people sometimes buy things they don't need?", "How do advertisements influence what people buy?",
       "Will traditional markets disappear in the future?", "Is it better to buy cheap products often or expensive products that last?"]})

MOCK = mock(9, LISTENING, READING, WRITING, SPEAKING)
