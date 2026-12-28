from kit import *

# ═════════════════════ LISTENING ═════════════════════
P1 = part(1, "Enrolling on an evening course", "You will hear a man phoning a college to enrol on an evening course.",
  {"A": "bf_isabella", "B": "am_adam"}, {"A": "Receptionist", "B": "Caller"}, [
  ("A", "Northfield Adult College, Sarah speaking."),
  ("B", "Oh, hello. I'm interested in one of your evening courses, and I'd like to enrol if there are still places."),
  ("A", "Certainly. Which course is it?"),
  ("B", "Photography. I think it's called Digital Photography for Beginners."),
  ("A", "Let me look. Yes, we have two groups. One meets on Tuesdays and the other on Thursdays."),
  ("B", "Tuesday would be better. I play football on Thursdays."),
  ("A", "Tuesday it is. It runs from seven until nine, for ten weeks, starting on the twenty-third of September."),
  ("B", "Great. And how much is it?"),
  ("A", "The full fee is ninety-five pounds, but if you're over sixty or a student, it's sixty-five."),
  ("B", "I'm afraid I'm neither, so ninety-five."),
  ("A", "Okay. Can I take your name?"),
  ("B", "Yes, it's Daniel Fairbrother."),
  ("A", "Could you spell the surname?"),
  ("B", "F, A, I, R, B, R, O, T, H, E, R."),
  ("A", "Thank you. And your address?"),
  ("B", "It's flat two, forty-seven Castle Street."),
  ("A", "Forty-seven Castle Street. And the postcode?"),
  ("B", "N, F, eight, three, P, W."),
  ("A", "And a phone number?"),
  ("B", "Oh seven nine one two, eight four four, three oh six."),
  ("A", "Lovely. Now, do you have your own camera?"),
  ("B", "I've got quite an old one. Is that a problem?"),
  ("A", "Not at all, any digital camera is fine. Some students even use their phone for the first few weeks. But you will need a memory card, because the college doesn't provide them."),
  ("B", "Okay. Anything else I should bring?"),
  ("A", "A notebook is useful. And the tutor, Mr Patel, usually asks students to bring a few photos they've taken before, on the first evening, so he can see what level everyone is."),
  ("B", "Fine. Where are the classes?"),
  ("A", "They're in the Hartley Building, room fourteen. That's the building next to the library, not the main building."),
  ("B", "And is there parking?"),
  ("A", "There is, but it fills up quickly. The car park behind the sports hall is usually emptier in the evenings."),
  ("B", "Thank you. How do I pay?"),
  ("A", "I can take a card payment now, or you can pay online using the reference number I'll email you."),
  ("B", "I'll pay online, thanks."),
], [form("Northfield Adult College — enrolment", [
  ("Course: Digital ______ for Beginners", ["Photography"], "'Digital Photography for Beginners'."),
  ("Day: ______", ["Tuesday", "Tuesdays"], "'Tuesday would be better.'"),
  ("Start date: ______ September", ["23rd", "23", "twenty-third"], "'starting on the twenty-third of September'."),
  ("Fee: £______", ["95", "ninety-five"], "He is not over sixty or a student, so ninety-five."),
  ("Name: Daniel ______", ["Fairbrother"], "Spelled F, A, I, R, B, R, O, T, H, E, R."),
  ("Address: Flat 2, 47 ______ Street", ["Castle"], "'forty-seven Castle Street'."),
  ("Students must buy their own ______", ["memory card"], "'you will need a memory card, because the college doesn't provide them'."),
  ("First evening: bring some ______ taken before", ["photos", "photographs"], "'bring a few photos they've taken before'."),
  ("Room: Hartley Building, room ______", ["14", "fourteen"], "'room fourteen'."),
  ("Best parking: behind the ______", ["sports hall"], "'The car park behind the sports hall is usually emptier'."),
], words="NO MORE THAN TWO WORDS AND/OR A NUMBER")])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 0, "w": 600, "h": 36, "name": "Station Road"}, {"x": 40, "y": 36, "w": 34, "h": 384}],
  "paths": [{"pts": [[74, 230], [560, 230]]}, {"pts": [[300, 230], [300, 390]]}, {"pts": [[300, 230], [300, 60]]}],
  "areas": [{"label": "Gate", "x": 74, "y": 214, "w": 60, "h": 32}, {"label": "Pond", "x": 420, "y": 290, "w": 150, "h": 100},
            {"label": "Orchard", "x": 400, "y": 60, "w": 180, "h": 130}],
  "blanks": [{"id": "A", "x": 190, "y": 160}, {"id": "B", "x": 190, "y": 310}, {"id": "C", "x": 360, "y": 300}, {"id": "D", "x": 240, "y": 380},
             {"id": "E", "x": 250, "y": 90}, {"id": "F", "x": 350, "y": 160}, {"id": "G", "x": 140, "y": 90}, {"id": "H", "x": 520, "y": 250}],
  "you": [104, 262]}

P2 = part(2, "Elmwood Community Garden", "You will hear the manager of a community garden talking to new volunteers.",
  {"A": "bm_george"}, {"A": "Manager"}, [
  ("A", "Hello everyone, and thank you for volunteering at Elmwood Community Garden. I'm Tom, the manager. First, let me show you on the map where everything is. We're standing just inside the gate, on the left side of the garden, next to Elm Lane."),
  ("A", "From the gate, the main path runs straight across the garden towards the east. Just to the left of the path, quite close to the gate, are the vegetable beds. That's where most of you will be working in the first few weeks."),
  ("A", "On the other side of the main path, opposite the vegetable beds, is the tool shed. Please always return tools there at the end of the day."),
  ("A", "About halfway along the main path, there's a smaller path going down towards the bottom of the garden. If you follow it, the composting area is on your left, between the path and the pond. Please don't put any cooked food in the compost, because it attracts rats."),
  ("A", "If you take the path from the same point but go up instead, towards Station Road, you'll see the greenhouse on your left, just before the road. We grow tomatoes and peppers in there."),
  ("A", "Finally, at the far end of the main path, beside the pond, is the meeting hut, where we have tea breaks and keep the first aid kit."),
  ("A", "Now a few words about how the garden works. It was set up eight years ago on land that used to be a car park belonging to the railway. These days we have around sixty volunteers, and most of the vegetables we grow go to a local food bank, although volunteers are welcome to take some home."),
  ("A", "We're open to volunteers on Wednesdays and Saturdays. Saturday mornings are the busiest, so if you prefer a quieter time, Wednesday afternoon is best."),
  ("A", "In terms of clothing, you don't need anything special, but please wear strong shoes, not sandals. We provide gloves. And this year, we're starting something new: once a month we'll invite children from the primary school next door to learn about growing food. We're looking for volunteers who'd like to help with that. If you're interested, please speak to Maria, who's organising it."),
], [lmap("Elmwood Community Garden", MAP2, "ABCDEFGH", [
    ("Vegetable beds", "A", "To the left of the main path, close to the gate."),
    ("Tool shed", "B", "Opposite the vegetable beds, on the other side of the path."),
    ("Composting area", "C", "Down the smaller path, on the left, between the path and the pond."),
    ("Greenhouse", "E", "Up towards Station Road, on the left, just before the road."),
    ("Meeting hut", "H", "At the far end of the main path, beside the pond."),
  ]),
  mcq([
    ("What was the site used for before the garden?", ["a railway car park", "a school playground", "a farm"], 0, "'land that used to be a car park belonging to the railway'."),
    ("Most of the vegetables grown in the garden", ["are sold at a market", "are given to a food bank", "are taken home by volunteers"], 1, "'most of the vegetables we grow go to a local food bank'."),
    ("When is the quietest time to volunteer?", ["Wednesday afternoon", "Saturday morning", "Saturday afternoon"], 0, "'Wednesday afternoon is best'."),
    ("Volunteers are asked to", ["bring their own gloves", "wear strong shoes", "wear old clothes"], 1, "'please wear strong shoes, not sandals. We provide gloves.'"),
    ("What new activity is starting this year?", ["cooking classes for adults", "monthly visits by local schoolchildren", "a weekly vegetable sale"], 1, "Children from the primary school once a month."),
  ]),
])

P3 = part(3, "A field trip report", "You will hear two geography students, Jack and Hana, talking to their tutor about a field trip report.",
  {"A": "bm_lewis", "B": "bf_emma", "C": "am_michael"}, {"A": "Jack", "B": "Hana", "C": "Tutor"}, [
  ("C", "So, Jack and Hana, how's the report on the coastal field trip going?"),
  ("B", "Quite well, I think. We've written up the measurements of the beach profiles, but we're not sure how much to say about the methods."),
  ("C", "Keep the methods section short. The examiners mainly want to see how you interpret the data. What did you find most interesting?"),
  ("A", "For me, it was how quickly the cliffs are retreating at the northern end of the bay. The local council records suggest almost two metres a year."),
  ("B", "But we found that the sea wall at the southern end seems to be making things worse further along the coast. The beach there is much narrower than it was in old photographs."),
  ("C", "That's a common effect. The wall stops sand moving along the beach naturally. Did you include the photographs?"),
  ("A", "We'd like to, but we're not sure about copyright."),
  ("C", "If they're from the local history archive, you can use them for coursework as long as you acknowledge the source."),
  ("B", "Okay, good. One problem we had was that our measurements on the second day were affected by the weather. It was very windy, so the readings might not be accurate."),
  ("C", "Then say so. Explaining the limitations of your data is a sign of a good report, not a weak one."),
  ("A", "We were also thinking of comparing our results with a study from another bay."),
  ("C", "That would strengthen it, but make sure the conditions are similar. A sheltered bay won't be comparable."),
  ("B", "Can we ask about the different coastal management options? We need to evaluate them."),
  ("C", "Go ahead."),
  ("B", "Well, beach nourishment, adding sand, seems to work, but it has to be repeated every few years, so it's expensive in the long run."),
  ("A", "Rock armour, the big boulders at the foot of the cliff, is cheaper, but local people complained that it spoils the view."),
  ("B", "Then there's managed retreat, basically letting the sea take some land and moving people away. It's probably the most sustainable, but it's very unpopular with residents who'd lose their homes."),
  ("A", "Groynes, the wooden barriers across the beach, were effective at trapping sand, but they're in very poor condition now."),
  ("B", "And the sea wall we've already discussed. It protects the town centre, but it causes problems further down the coast."),
  ("C", "Good. That gives you a clear structure for your evaluation section."),
], [mcq([
    ("The tutor says the methods section should", ["include every measurement", "be brief", "come at the end of the report"], 1, "'Keep the methods section short.'"),
    ("Jack was most interested in", ["the speed of cliff erosion", "the history of the bay", "the width of the beach"], 0, "Cliffs retreating almost two metres a year."),
    ("What does Hana say about the beach near the sea wall?", ["It has become wider.", "It has become narrower.", "It has disappeared completely."], 1, "'much narrower than it was in old photographs'."),
    ("The students can use the old photographs if they", ["pay a small fee", "ask the council", "name where they came from"], 2, "'as long as you acknowledge the source'."),
    ("What does the tutor say about the windy day?", ["They should repeat the measurements.", "They should leave out the data.", "They should explain the problem."], 2, "'Then say so. Explaining the limitations ... is a sign of a good report'."),
  ]),
  match("Comments", [("A", "has to be done again regularly"), ("B", "is disliked because of how it looks"), ("C", "needs repairing"),
                     ("D", "is the most expensive to build"), ("E", "is opposed by people who live nearby"), ("F", "causes problems in another place")], [
    ("Beach nourishment", "A", "'it has to be repeated every few years'."),
    ("Rock armour", "B", "'local people complained that it spoils the view'."),
    ("Managed retreat", "E", "'very unpopular with residents who'd lose their homes'."),
    ("Groynes", "C", "'they're in very poor condition now'."),
    ("Sea wall", "F", "'it causes problems further down the coast'."),
  ], "What do the students say about each coastal management method? Choose FIVE answers from the box and write the correct letter, A–F."),
])

P4 = part(4, "The history of glass", "You will hear part of a lecture on the history of glass.",
  {"A": "bf_emma"}, {"A": "Lecturer"}, [
  ("A", "In today's lecture, I'm going to talk about one of the most useful materials ever invented: glass. We tend to take it for granted, but glass has shaped science, architecture and daily life in ways that few other materials have."),
  ("A", "Glass is made mainly from sand, or more precisely silica, heated to a very high temperature until it melts. Natural glass does exist. For example, when lightning strikes sand, it can form glass tubes, and volcanoes produce a black glass called obsidian, which early humans used to make sharp tools."),
  ("A", "The first man-made glass appeared in Mesopotamia about four and a half thousand years ago. At first, it was used mainly for beads and decorations, and it was extremely valuable, often more so than gold. The great breakthrough came around the first century BC, probably in the region of modern Syria, with the invention of glassblowing. A worker blew air through a metal tube into a lump of hot glass, creating a bubble that could be shaped. This made glass vessels much cheaper and faster to produce, and the Romans spread the technique across their empire."),
  ("A", "In the Middle Ages, the island of Murano, near Venice, became the centre of European glassmaking. Glassmakers were moved there partly to reduce the risk of fire in the city, but also so that their secrets could be protected. They were treated almost like nobility, but they were not allowed to leave the republic."),
  ("A", "One of the most important developments for science was the use of glass for lenses. By the late thirteenth century, spectacles were being made in Italy, and three centuries later, lenses made possible two instruments that changed our understanding of the world: the microscope and the telescope."),
  ("A", "Window glass, however, remained expensive for a long time. In England, there was even a tax on windows, which is why you can still see old houses with some windows bricked up. Large, flat sheets of glass only became cheap in the twentieth century, when a new process was developed in which molten glass was poured onto a bath of liquid tin. The glass floated on the tin and spread out evenly, producing a perfectly smooth surface. Almost all window glass today is still made this way."),
  ("A", "Finally, glass is now at the heart of modern communications. Optical fibres, thin strands of very pure glass, carry information as pulses of light, and they form the backbone of the internet. And because glass can be recycled again and again without losing quality, it is also an important part of efforts to reduce waste."),
], [form("The history of glass", [
  ("Glass is made mainly from ______.", ["sand", "silica"], "'made mainly from sand, or more precisely silica'."),
  ("Volcanoes produce a black glass called ______.", ["obsidian"], "'a black glass called obsidian'."),
  ("Early man-made glass was used for beads and was sometimes worth more than ______.", ["gold"], "'often more so than gold'."),
  ("Glassblowing used a metal ______ to blow air into hot glass.", ["tube"], "'through a metal tube'."),
  ("Glassmakers moved to Murano partly because of the danger of ______.", ["fire"], "'to reduce the risk of fire in the city'."),
  ("Murano glassmakers were not permitted to ______ the republic.", ["leave"], "'they were not allowed to leave the republic'."),
  ("By the late 13th century, ______ were made in Italy.", ["spectacles", "glasses"], "'spectacles were being made in Italy'."),
  ("England once had a ______ on windows.", ["tax"], "'a tax on windows'."),
  ("Modern flat glass is made by floating it on liquid ______.", ["tin"], "'a bath of liquid tin'."),
  ("Optical fibres carry information as pulses of ______.", ["light"], "'as pulses of light'."),
], kind="notes", words="ONE WORD ONLY")])

LISTENING = dict(title="An Evening Course, a Community Garden, Coastal Erosion and Glass", parts=[P1, P2, P3, P4])

# ═════════════════════ READING ═════════════════════
R1 = passage("Cork: A Remarkable Material", [
  ("A", "Cork is the bark of the cork oak, a tree that grows mainly in the western Mediterranean, particularly in Portugal and Spain. Unlike almost any other tree, the cork oak can have its bark removed without being harmed. The first harvest takes place when the tree is around twenty-five years old, and it can then be stripped every nine years for the rest of its life, which may last two hundred years. Portugal alone produces about half of the world's cork, and the industry supports thousands of rural jobs in regions where few other forms of employment exist. Cork oak forests, known in Portugal as montado, are also used for grazing sheep and pigs and for growing cereals between the trees, creating a mixed landscape that has been managed in much the same way for centuries."),
  ("B", "Harvesting is still done entirely by hand, using a special axe, and it requires considerable skill. The worker makes a series of cuts in the bark and then carefully peels it away in large sheets, taking care not to damage the living layer beneath. A careless cut can leave a scar that affects the quality of future harvests, so experienced harvesters are among the best-paid agricultural workers in Portugal. The work takes place only in early summer, when the tree is growing actively and the bark separates most easily. After stripping, the trunk turns a deep reddish-brown, and the harvester paints a number on it showing the last digit of the year, so that everyone knows when the tree may be harvested again."),
  ("C", "The unique properties of cork come from its structure. Under a microscope, it consists of millions of tiny cells, each filled with a gas similar to air. A single cubic centimetre contains around forty million cells. This structure makes cork extremely light, so that it floats, and highly compressible: it can be squeezed to half its size and will then return to its original shape. It is also waterproof, resistant to fire and a very poor conductor of heat, which makes it an excellent insulator. The English scientist Robert Hooke, examining cork through an early microscope in 1665, was so struck by its honeycomb structure that he used the word 'cell' to describe it, a term later adopted throughout biology."),
  ("D", "For centuries, the most important use of cork has been as a stopper for wine bottles, a use that became widespread in the seventeenth century, when glass bottles began to be produced in large numbers. About seventy per cent of the value of the cork industry still comes from stoppers. Cork allows tiny amounts of oxygen to pass into the wine, which some winemakers believe improves its flavour over time. Others disagree, arguing that the effect is too small to matter, and the question remains a subject of lively debate among experts."),
  ("E", "In the 1990s, however, the industry faced a serious threat. A chemical compound known as TCA, which can form in cork, was found to give some wines an unpleasant smell described as 'mouldy' or like 'wet cardboard'. Wine producers, frustrated by the problem, began to switch to plastic stoppers and screw caps, and cork's share of the market fell sharply. Environmental groups warned that if demand for cork collapsed, the cork oak forests, which are home to rare species such as the Iberian lynx, could be cleared for other forms of agriculture. Some estimates suggested that thousands of jobs and large areas of forest could be lost within a generation."),
  ("F", "The industry responded by investing heavily in research. New methods of cleaning cork with steam were developed, and laboratories now test individual stoppers for TCA before they are sold. As a result, the incidence of affected wines has fallen dramatically, and cork has regained much of its lost market share. At the same time, producers have promoted cork as a sustainable material, pointing out that cork oak forests absorb large quantities of carbon dioxide, and that stripping the bark appears to increase the amount the trees absorb."),
  ("G", "Today, cork is finding new markets. It is used for flooring and wall coverings, in shoes and fashion accessories, and in the aerospace industry, where its lightness and resistance to heat make it valuable for protecting spacecraft. Waste from stopper production is ground into granules and used for everything from insulation panels to sports surfaces, so that almost nothing is thrown away."),
], [
  tfng([
    ("Cork oaks are damaged when their bark is removed.", "FALSE", "Paragraph A: the bark can be removed 'without being harmed'."),
    ("Cork is harvested by machine on the largest farms.", "FALSE", "Paragraph B: 'still done entirely by hand'."),
    ("Cork harvesters earn more than most other farm workers in Portugal.", "TRUE", "Paragraph B: 'among the best-paid agricultural workers in Portugal'."),
    ("Robert Hooke was the first person to grow cork oaks in England.", "NOT GIVEN", "Paragraph C only mentions him examining cork."),
    ("Some winemakers think cork helps wine to taste better as it ages.", "TRUE", "Paragraph D: 'improves its flavour over time'."),
  ]),
  complete([
    ("The cork oak can be stripped every ______ years.", ["nine", "9"], "Paragraph A."),
    ("Harvesting takes place in early ______.", ["summer"], "Paragraph B."),
    ("Each cell of cork is filled with a ______.", ["gas"], "Paragraph C: 'filled with a gas similar to air'."),
    ("Around seventy per cent of the industry's value comes from ______.", ["stoppers"], "Paragraph D."),
  ], words="ONE WORD AND/OR A NUMBER"),
  matchinfo("ABCDEFG", [
    ("a threat to wildlife habitats", "E", "Paragraph E: Iberian lynx and forests being cleared."),
    ("the origin of a scientific term", "C", "Paragraph C: Hooke and the word 'cell'."),
    ("uses for waste material", "G", "Paragraph G: granules from stopper waste."),
    ("a way of checking products before sale", "F", "Paragraph F: laboratories test individual stoppers."),
  ]),
])

R2 = passage("How Animals Find Their Way", [
  ("A", "Every autumn, billions of birds leave their breeding grounds and fly thousands of kilometres to spend the winter in warmer regions. Some, like the Arctic tern, travel from one end of the planet to the other. Others, such as the tiny bar-tailed godwit, fly non-stop across the Pacific Ocean for more than ten days without food or rest. Perhaps even more remarkable is that many birds return to exactly the same nesting site year after year. How they manage this has puzzled scientists for centuries."),
  ("B", "Early researchers believed that birds relied mainly on landmarks such as coastlines, rivers and mountains. Landmarks do matter, particularly near the end of a journey, but they cannot explain how birds cross featureless oceans, or how young birds making their first migration alone find their way to places they have never seen. In one experiment, young starlings caught in the Netherlands were taken to Switzerland and released; they continued to fly in their original direction and ended up in Spain rather than in their usual winter home, while adult birds corrected their course. Clearly, other systems must be involved."),
  ("C", "One of these is the sun. In the 1950s, the German biologist Gustav Kramer kept starlings in circular cages and noticed that, during the migration season, they became restless and hopped repeatedly in the direction they would normally fly. When he used mirrors to change the apparent position of the sun, the birds changed direction accordingly. Because the sun moves across the sky during the day, using it as a compass requires an internal clock, and experiments in which birds' sense of time was shifted by keeping them under artificial light confirmed that they adjust for the time of day."),
  ("D", "Many birds, however, migrate at night. In a famous series of experiments in a planetarium, Stephen Emlen showed that young indigo buntings learn to recognise the pattern of stars around the Pole Star, the point in the northern sky around which the stars appear to rotate. Birds raised without a view of the night sky were unable to orient themselves correctly, suggesting that this ability is learned rather than inherited. When the planetarium sky was rotated so that a different star appeared to be at the centre, the birds treated that star as if it were north, confirming that it is the pattern of rotation, rather than any particular star, that they learn."),
  ("E", "The most mysterious system is the ability to sense the Earth's magnetic field. In the 1960s, experiments showed that European robins kept indoors, with no view of the sun or stars, still oriented themselves in the correct direction, but became confused when the magnetic field around them was artificially altered. For decades, the mechanism remained unknown. One theory suggested that tiny particles of a magnetic mineral in birds' beaks acted like compass needles. More recent research points to a protein in the eye, called cryptochrome, which may allow birds literally to 'see' the magnetic field as a pattern of light and shade overlaid on their normal vision."),
  ("F", "Smell may also play a role, particularly for seabirds. Shearwaters whose sense of smell was temporarily blocked were much less successful at returning home from distant release points than birds whose sense of smell was normal. It is thought that they build up a 'smell map' of the ocean based on chemicals released by plankton and other sources, although how detailed this map might be is still debated. Homing pigeons, too, appear to use smell, although for them it seems to be only one of several sources of information."),
  ("G", "Most scientists now believe that birds use several systems together, relying on different cues at different stages of a journey and using one to check another. This flexibility may also help them cope with changing conditions. However, there is growing concern that human activity is interfering with these abilities. Artificial light can disorient night-flying birds, and some studies suggest that electromagnetic noise from electronic equipment may disrupt the magnetic sense, although the evidence for this remains limited."),
], [
  headings(["Using the night sky", "A sense that remains partly unexplained", "Why landmarks are not enough", "The role of chemical signals",
            "Following the movement of the sun", "Training birds to return home", "Combining methods and new threats"], [
    ("B", "iii", "Paragraph B: landmarks 'cannot explain how birds cross featureless oceans'."),
    ("C", "v", "Paragraph C: Kramer's sun-compass experiments."),
    ("D", "i", "Paragraph D: indigo buntings and the stars."),
    ("E", "ii", "Paragraph E: the magnetic sense — 'the mechanism remained unknown'."),
    ("F", "iv", "Paragraph F: smell maps from chemicals."),
    ("G", "vii", "Paragraph G: several systems together; artificial light and electromagnetic noise."),
  ]),
  features("List of Researchers", [("A", "Gustav Kramer"), ("B", "Stephen Emlen"), ("C", "researchers who studied European robins")], [
    ("Birds could find the right direction without seeing the sky.", "C", "Paragraph E."),
    ("Birds changed direction when the sun appeared to move.", "A", "Paragraph C: mirrors."),
    ("Young birds learn to use a pattern of stars.", "B", "Paragraph D."),
  ], "Match each finding with the correct researcher or researchers, A, B or C."),
  rmcq([
    ("What is said about the bar-tailed godwit?", ["It returns to a different nest each year.", "It flies for over ten days without stopping.", "It travels with the Arctic tern.", "It migrates only at night."], 1, "Paragraph A."),
    ("Why does a bird using the sun need an internal clock?", ["because the sun's position changes during the day", "because it flies at night", "because it migrates in autumn", "because it lives in a cage"], 0, "Paragraph C."),
    ("According to recent research, the magnetic sense may be linked to", ["particles in the beak", "a protein in the eye", "the bird's sense of smell", "changes in temperature"], 1, "Paragraph E: cryptochrome."),
    ("What does the writer say about electromagnetic noise?", ["It is the main threat to migration.", "It has been proven to harm birds.", "There is not yet strong evidence of harm.", "It only affects seabirds."], 2, "Paragraph G: 'the evidence for this remains limited'."),
  ]),
])

R3 = passage("In Defence of Boredom", [
  ("A", "Boredom has a bad reputation. It is associated with laziness, wasted time and even, in some studies, with risky behaviour such as overeating, gambling and dangerous driving. Parents worry when their children complain of having nothing to do, and employers worry about bored staff. In response, we have filled almost every spare moment with entertainment: a few seconds waiting for a bus or a kettle to boil is now enough to check a phone. Yet a growing number of psychologists argue that this constant stimulation comes at a cost, and that boredom, far from being useless, plays an important role in our lives."),
  ("B", "One argument is that boredom works as a signal, much like hunger or pain. Just as hunger tells us that we need food, boredom tells us that our current activity is not meeting our needs and that we should look for something more meaningful. The psychologist Erin Westgate describes boredom as the result of two problems: either a task does not hold our attention, or it does not feel worthwhile. On this view, the discomfort of boredom is useful precisely because it pushes us to change what we are doing. Suppressing it immediately with a phone, she suggests, is like taking a painkiller without asking why the pain is there."),
  ("C", "A second argument concerns creativity. In a frequently cited experiment, researchers at the University of Central Lancashire asked one group of participants to spend fifteen minutes copying numbers from a telephone directory, a deliberately dull task, while another group went straight to the next stage. Both groups were then asked to think of as many uses as possible for a pair of plastic cups. Those who had been bored came up with more ideas, and their ideas were rated as more original. The researchers suggested that boredom encourages the mind to wander, and that daydreaming allows unexpected connections to form."),
  ("D", "Not everyone is convinced. Critics point out that the effect in such experiments is often small and has not always been reproduced. Moreover, there is a difference between short periods of boredom and chronic boredom, which is linked to depression and poor health. A teenager who is occasionally bored on a long car journey is in a very different situation from a worker trapped for years in a monotonous job, and it would be a mistake to romanticise the latter. Some researchers also argue that people who are frequently bored in their free time may lack the skills needed to find activities that engage them, a problem that cannot be solved simply by encouraging more boredom."),
  ("E", "There is also evidence that people find it surprisingly hard to tolerate even brief periods without stimulation. In a well-known study at the University of Virginia, participants were left alone in a room for between six and fifteen minutes with nothing to do except think. They had been shown a button that would give them a mild electric shock, and most had said beforehand that they would pay money to avoid such a shock. Nevertheless, a quarter of the women and two-thirds of the men chose to shock themselves at least once rather than simply sit with their thoughts. One man pressed the button 190 times. The researchers concluded that the mind, left without anything to focus on, finds itself in an uncomfortable state that many people will go to great lengths to escape."),
  ("F", "If boredom does have benefits, how should we respond to it? Some educators argue that children should be given more unstructured time, without screens or organised activities, so that they learn to generate their own ideas and entertainment. Others suggest that adults should deliberately build 'boring' periods into their day, such as walking without headphones. The aim is not to seek out boredom for its own sake, but to stop treating every moment of it as a problem to be solved instantly. Some companies have even experimented with meetings in which phones are collected at the door, reporting that discussions became shorter and more focused as a result."),
  ("G", "Ultimately, the question may be less about boredom itself than about our relationship with it. In a world designed to capture our attention, the ability to tolerate a little emptiness may be becoming a rare and valuable skill. As the philosopher Bertrand Russell wrote almost a century ago, a generation that cannot endure boredom will be a generation of little men, cut off from the slow processes of nature."),
], [
  tfng([
    ("Boredom has been linked in some research with dangerous activities.", "YES", "Paragraph A: risky behaviour such as gambling and dangerous driving."),
    ("Westgate believes people should always deal with boredom immediately.", "NO", "Paragraph B: suppressing it immediately is like taking a painkiller without asking why."),
    ("The results of the cup experiment have been confirmed by every later study.", "NO", "Paragraph D: the effect 'has not always been reproduced'."),
    ("Chronic boredom can be connected with health problems.", "YES", "Paragraph D: linked to depression and poor health."),
    ("The participants in the Virginia study were all university students.", "NOT GIVEN", "Paragraph E does not say who the participants were."),
  ], yn=True),
  rmcq([
    ("In paragraph B, boredom is compared to hunger because both", ["are unpleasant", "tell us that something needs to change", "can be ignored safely", "affect our health"], 1, "Boredom tells us our activity is not meeting our needs."),
    ("In the Lancashire experiment, the bored participants", ["finished the task more quickly", "produced more original ideas", "refused to continue", "found the cups more interesting"], 1, "Paragraph C."),
    ("What does the writer say about the worker in a monotonous job?", ["Their boredom should not be seen as positive.", "They are more creative than other workers.", "They usually change jobs.", "They are similar to bored teenagers."], 0, "Paragraph D: 'it would be a mistake to romanticise the latter'."),
    ("The Virginia study showed that many people", ["enjoy thinking alone", "prefer a shock to doing nothing", "cannot remember their thoughts", "are afraid of electricity"], 1, "Paragraph E."),
  ]),
  complete([
    ("Some educators want children to have more ______ time.", ["unstructured"], "Paragraph F."),
    ("Adults could try walking without ______.", ["headphones"], "Paragraph F."),
    ("Boredom may encourage the mind to ______, allowing new connections.", ["wander"], "Paragraph C."),
    ("The ability to tolerate emptiness may be becoming a rare ______.", ["skill"], "Paragraph G."),
    ("Bertrand Russell linked boredom to the slow processes of ______.", ["nature"], "Paragraph G."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="Cork · How Animals Find Their Way · In Defence of Boredom", passages=[R1, R2, R3])

# ═════════════════════ WRITING ═════════════════════
WRITING = dict(title="Tourist Numbers and Learning Online",
  t1={"prompt": "The line graph below shows the number of international tourists visiting three cities between 2010 and 2024.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "line", "title": "International tourists (millions)", "unit": "million", "x": ["2010", "2012", "2014", "2016", "2018", "2020", "2022", "2024"],
                "series": [{"name": "Samarkand", "values": [0.3, 0.4, 0.5, 0.7, 1.1, 0.2, 1.3, 2.1]},
                           {"name": "Lisbon", "values": [3.1, 3.4, 4.0, 4.6, 5.2, 1.4, 4.9, 6.0]},
                           {"name": "Prague", "values": [5.0, 5.4, 5.6, 5.9, 6.1, 1.6, 4.8, 5.7]}]}},
  t2={"prompt": "Some people think that online courses will soon replace traditional classroom teaching in universities.\n\nTo what extent do you agree or disagree?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

# ═════════════════════ SPEAKING ═════════════════════
SPEAKING = dict(title="Reading and Books",
  p1={"topic": "reading", "qs": ["Do you enjoy reading? Why or why not?", "What kind of things do you usually read?",
       "Did you read a lot when you were a child?", "Do you prefer paper books or e-books?"]},
  p2={"card": "Describe a book that had a strong effect on you.",
      "bullets": ["what the book was", "when you read it", "what it was about"], "explain": "and explain why it affected you so much."},
  p3={"topic": "reading habits in society", "qs": ["Why do you think fewer young people read books for pleasure today?",
       "What can parents do to encourage children to read?", "Will printed books disappear in the future?",
       "Is it better to read the book or watch the film? Why?"]})

MOCK = mock(2, LISTENING, READING, WRITING, SPEAKING)
