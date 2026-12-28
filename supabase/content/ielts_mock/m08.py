from kit import *

P1 = part(1, "A furniture delivery problem", "You will hear a man phoning a furniture shop about an order.",
  {"A": "bf_isabella", "B": "am_michael"}, {"A": "Customer service", "B": "Customer"}, [
  ("A", "Homewood Furniture, customer service. This is Anna."),
  ("B", "Hello. I'm calling about a sofa I ordered. It was delivered yesterday, but there's a problem with it."),
  ("A", "I'm sorry to hear that. Could I have your order number, please?"),
  ("B", "Yes, it's H, W, seven, three, five, eight, two."),
  ("A", "Thank you. And your name?"),
  ("B", "Peter Vasquez. That's V, A, S, Q, U, E, Z."),
  ("A", "Okay, I can see the order here. A three-seater sofa in dark blue. What's the problem?"),
  ("B", "Well, the colour is right, but one of the legs is broken. It looks as though it was damaged during delivery. Also, there's a small tear in the fabric on the back."),
  ("A", "I'm very sorry. Did the delivery team notice it?"),
  ("B", "No, they left before I unwrapped it. I took some photos this morning."),
  ("A", "That's very helpful. Could you email them to us? The address is returns at homewood dot com."),
  ("B", "Sure. What happens next?"),
  ("A", "We can either replace the whole sofa or send a technician to repair it. A replacement would take about three weeks, because that colour isn't in stock at the moment. A repair could be done much sooner."),
  ("B", "Hmm. I'd prefer a replacement, really. I don't think the tear can be repaired invisibly."),
  ("A", "That's understandable. We'll collect the damaged sofa when we deliver the new one, so you're not left without one. Is there a day that suits you best for delivery?"),
  ("B", "Thursdays are best, because I work from home that day."),
  ("A", "Thursday, noted. And the delivery address is still forty-three Willow Crescent?"),
  ("B", "Yes, that's right. Oh, one thing: last time the driver couldn't find the house. It's actually at the end of a narrow lane behind the church, so it's a good idea to call me when they arrive."),
  ("A", "I'll add a note for the driver. Is the best number oh seven nine six six, one two oh, four seven seven?"),
  ("B", "Yes, that's it."),
  ("A", "Because of the inconvenience, we'd also like to offer you a voucher for fifty pounds, which you can use in any of our stores or online."),
  ("B", "That's kind, thank you."),
  ("A", "And finally, I'd like to ask: how would you rate the delivery team's service overall, apart from the damage?"),
  ("B", "Honestly, they were polite, but they were in a real hurry."),
], [form("Customer complaint form", [
  ("Customer name: Peter ______", ["Vasquez"], "Spelled V, A, S, Q, U, E, Z."),
  ("Item: three-seater sofa, colour: ______", ["dark blue", "blue"], "'A three-seater sofa in dark blue.'"),
  ("Problems: broken ______ and a tear in the fabric", ["leg"], "'one of the legs is broken'."),
  ("Customer has sent ______ by email", ["photos", "photographs"], "'I took some photos'."),
  ("Replacement will take about ______ weeks", ["3", "three"], "'about three weeks'."),
  ("Preferred delivery day: ______", ["Thursday", "Thursdays"], "'Thursdays are best'."),
  ("Address: 43 ______ Crescent", ["Willow"], "'forty-three Willow Crescent'."),
  ("House is behind the ______", ["church"], "'a narrow lane behind the church'."),
  ("Compensation: a voucher worth £______", ["50", "fifty"], "'a voucher for fifty pounds'."),
  ("Comment on delivery team: polite but in a ______", ["hurry"], "'they were in a real hurry'."),
], words="NO MORE THAN TWO WORDS AND/OR A NUMBER")])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 200, "w": 600, "h": 40, "name": "High Street"}, {"x": 400, "y": 0, "w": 36, "h": 200, "name": "Mill Lane"}, {"x": 140, "y": 240, "w": 36, "h": 180}],
  "areas": [{"label": "Town hall", "x": 20, "y": 270, "w": 110, "h": 80}, {"label": "River", "x": 0, "y": 0, "w": 380, "h": 50},
            {"label": "Market square", "x": 200, "y": 270, "w": 140, "h": 100}],
  "blanks": [{"id": "A", "x": 260, "y": 130}, {"id": "B", "x": 470, "y": 290}, {"id": "C", "x": 90, "y": 140}, {"id": "D", "x": 480, "y": 100},
             {"id": "E", "x": 350, "y": 110}, {"id": "F", "x": 540, "y": 380}, {"id": "G", "x": 365, "y": 320}, {"id": "H", "x": 470, "y": 30}],
  "you": [80, 255]}

P2 = part(2, "A walking tour of Brookfield", "You will hear a tour guide talking to tourists at the start of a walking tour of a small town.",
  {"A": "bm_george"}, {"A": "Guide"}, [
  ("A", "Good morning, everyone, and welcome to Brookfield. I'm Michael, and I'll be leading today's walking tour. We're standing outside the town hall, which is on the south side of the High Street, at the western end of the town."),
  ("A", "Before we start, let me point out a few places on your map so you can find them later. Directly across the High Street from where we are, on the north side, is the old corn exchange. Today it's used as an art gallery, and entry is free."),
  ("A", "If you walk east along the High Street, you'll pass the market square on your right. Just beyond it, on the same side of the road, is the tourist information centre. They sell guidebooks and tickets for the boat trips."),
  ("A", "Further along, Mill Lane goes off to the left, heading north towards the river. The museum is on the right-hand side of Mill Lane, just past the junction. It's housed in an old water mill, and you can still see the wheel turning."),
  ("A", "Back on the High Street, a little further east on the right, just past the end of Mill Lane, is the oldest pub in town, the Swan, which dates from fourteen eighty. And finally, if you walk to the far eastern end of the High Street and turn right, you'll find the bus station in the bottom right corner of the map."),
  ("A", "A bit of history. Brookfield grew up as a market town in the twelfth century, when the king gave it permission to hold a weekly market. It became rich from the wool trade, which is why so many of the buildings are made of stone rather than wood. In the nineteenth century, the railway bypassed the town, which meant it didn't expand like its neighbours, and that's why the centre has been so well preserved."),
  ("A", "The market is still held every Wednesday, and on the first Saturday of each month there's a farmers' market with local produce. If you're here on Sunday, the church bells are rung at ten, and visitors are welcome to climb the tower afterwards, although I should warn you there are a hundred and twenty steps."),
  ("A", "Right, our first stop is the church, which is about five minutes' walk. Please stay together, as the pavements are quite narrow."),
], [lmap("Brookfield town centre", MAP2, "ABCDEFGH", [
    ("Corn exchange (art gallery)", "C", "Directly across the High Street from the town hall, on the north side."),
    ("Tourist information centre", "G", "Just beyond the market square, on the right."),
    ("Museum", "D", "On the right-hand side of Mill Lane, just past the junction."),
    ("The Swan", "B", "Further east on the right, just past the end of Mill Lane."),
    ("Bus station", "F", "Far eastern end, turn right, bottom right corner."),
  ]),
  mcq([
    ("Brookfield first became important because it", ["had a royal castle", "was allowed to hold a market", "was on a major river route"], 1, "'the king gave it permission to hold a weekly market'."),
    ("Why are many buildings made of stone?", ["Wood was scarce.", "The town became rich from wool.", "There were many fires."], 1, "'It became rich from the wool trade'."),
    ("The town centre is well preserved because", ["the railway did not pass through it", "it was protected by law", "few people lived there"], 0, "'the railway bypassed the town'."),
    ("When is the farmers' market held?", ["every Wednesday", "on the first Saturday of the month", "every Sunday"], 1, "'on the first Saturday of each month'."),
    ("What does the guide say about the church tower?", ["It is closed to visitors.", "It has many steps.", "It offers views of the river."], 1, "'there are a hundred and twenty steps'."),
  ]),
])

P3 = part(3, "Students and part-time work", "You will hear two sociology students, Aisha and Josh, discussing a survey about students' part-time jobs.",
  {"A": "bf_emma", "B": "am_adam"}, {"A": "Aisha", "B": "Josh"}, [
  ("A", "Josh, I've finished entering the survey data on part-time work. Do you want to go through the main results?"),
  ("B", "Yes, please. How many students actually have a job?"),
  ("A", "About sixty per cent. That's higher than the national figure we found, which was around half."),
  ("B", "Maybe because rents in this city are so high. What kind of work do most of them do?"),
  ("A", "Hospitality, mainly: cafés, bars and restaurants. Retail was second. Very few work in jobs connected with their degree."),
  ("B", "That's a pity. It means they're not gaining relevant experience."),
  ("A", "Well, interestingly, when we asked what they'd gained, most said communication skills and time management, which are useful in any job."),
  ("B", "True. And what about the effect on their studies?"),
  ("A", "Students working fewer than fifteen hours a week said it made little difference. Above that, many said they'd missed lectures or handed in work late."),
  ("B", "That fits with the research we read. So fifteen hours seems to be a kind of limit."),
  ("A", "Exactly. Now, we also asked them about the problems they faced at work. Let me read you the main ones."),
  ("B", "Go on."),
  ("A", "The most common complaint was irregular hours. Many said they only found out their shifts a few days in advance, which made it hard to plan their studying."),
  ("B", "And pay?"),
  ("A", "Actually, fewer students complained about pay than I expected. Most were paid at least the minimum wage."),
  ("B", "What about the attitude of employers?"),
  ("A", "Mixed. Some said their managers were very understanding during exams, others said they'd been refused time off."),
  ("B", "And travel?"),
  ("A", "A lot of students said the journey to work took too long, especially those working in the out-of-town shopping centre, because there's no direct bus."),
  ("B", "And tiredness, I suppose, for the ones working late shifts?"),
  ("A", "Yes, that was a big one, particularly for people working in bars until two or three in the morning. Several said they'd fallen asleep in morning lectures."),
], [mcq([
    ("What percentage of students in the survey have a job?", ["about 50%", "about 60%", "about 70%"], 1, "'About sixty per cent.'"),
    ("Josh thinks the figure is high because", ["the university encourages work", "housing costs are high", "jobs are easy to find"], 1, "'rents in this city are so high'."),
    ("Most students work in", ["shops", "cafés, bars and restaurants", "jobs related to their degree"], 1, "'Hospitality, mainly'."),
    ("What did most students say they had gained from working?", ["subject knowledge", "general skills such as communication", "useful contacts"], 1, "'communication skills and time management'."),
    ("Working more than fifteen hours a week often led to", ["better grades", "missed lectures and late work", "dropping out"], 1, "'many said they'd missed lectures or handed in work late'."),
  ]),
  match("Findings", [("A", "was mentioned less than expected"), ("B", "made it difficult to plan study time"), ("C", "varied between employers"),
                     ("D", "was a problem for those working far away"), ("E", "affected those who worked at night"), ("F", "led many students to change jobs")], [
    ("irregular hours", "B", "'which made it hard to plan their studying'."),
    ("pay", "A", "'fewer students complained about pay than I expected'."),
    ("attitude of employers", "C", "'Mixed. Some said ... others said ...'"),
    ("travel", "D", "'especially those working in the out-of-town shopping centre'."),
    ("tiredness", "E", "'people working in bars until two or three in the morning'."),
  ], "What did the survey find about each problem? Choose FIVE answers from the box and write the correct letter, A–F."),
])

P4 = part(4, "The story of salt", "You will hear part of a lecture about the history of salt.",
  {"A": "af_heart"}, {"A": "Lecturer"}, [
  ("A", "Today we tend to think of salt as something cheap, even unhealthy if we eat too much of it. But for most of human history, salt was one of the most valuable substances on Earth, and the search for it shaped trade routes, cities and even wars."),
  ("A", "Why was salt so important? The main reason is preservation. Before refrigeration, salting was one of the few reliable ways to stop meat and fish from going bad. Salt draws water out of food, and bacteria cannot grow without water. Salted fish, especially cod and herring, could be stored for months and transported over long distances, which made it possible to feed armies and sailors."),
  ("A", "Salt was obtained in two main ways. In warm coastal areas, seawater was let into shallow pools, where the sun evaporated the water, leaving salt behind. In cooler or inland regions, salt was mined from underground deposits, the remains of ancient seas. Some of these mines are enormous. The Wieliczka mine in Poland was worked for more than seven hundred years, and miners carved entire chapels out of the salt, including statues and chandeliers."),
  ("A", "Because salt was essential and could only be produced in certain places, it was easy for rulers to control and tax. In China, a government monopoly on salt provided a large part of state income for over two thousand years. In France, a much-hated salt tax called the gabelle was one of the grievances that led to the French Revolution. And in India in nineteen thirty, Mahatma Gandhi led a march of nearly four hundred kilometres to the sea to make salt in protest against British taxes, a symbolic act that attracted attention around the world."),
  ("A", "Salt has also left its mark on language. The word 'salary' is often said to come from the Latin word for salt, because Roman soldiers were supposedly paid in salt, although historians now think this story is probably not accurate. What is clear is that many place names contain words for salt. In England, towns whose names end in '-wich', such as Nantwich and Middlewich, were often centres of salt production."),
  ("A", "In the twentieth century, refrigeration greatly reduced the need for salt in preserving food, and new methods of extraction made it cheap. Today, only a small proportion of the salt produced is eaten. The majority is used by the chemical industry, for example in the manufacture of plastics and glass, and a large amount is spread on roads in winter to prevent ice from forming."),
], [form("The history of salt", [
  ("Salt removes ______ from food, preventing bacteria.", ["water"], "'Salt draws water out of food'."),
  ("Salted cod and herring fed armies and ______.", ["sailors"], "'feed armies and sailors'."),
  ("Coastal salt: the ______ evaporated seawater in pools.", ["sun"], "'where the sun evaporated the water'."),
  ("Miners at Wieliczka carved ______ out of salt.", ["chapels"], "'miners carved entire chapels out of the salt'."),
  ("China's salt ______ provided state income for 2,000 years.", ["monopoly"], "'a government monopoly on salt'."),
  ("The French salt tax was called the ______.", ["gabelle"], "'a much-hated salt tax called the gabelle'."),
  ("Gandhi's march was a protest against British ______.", ["taxes"], "'in protest against British taxes'."),
  ("English towns ending in '-wich' were often centres of salt ______.", ["production"], "'centres of salt production'."),
  ("Most salt today is used by the ______ industry.", ["chemical"], "'The majority is used by the chemical industry'."),
  ("Salt is spread on roads to prevent ______.", ["ice"], "'to prevent ice from forming'."),
], kind="notes", words="ONE WORD ONLY")])

LISTENING = dict(title="A Furniture Complaint, a Town Walking Tour, Student Jobs and Salt", parts=[P1, P2, P3, P4])

R1 = passage("The Invention of Writing", [
  ("A", "Writing is so central to modern life that it is easy to forget it is a relatively recent invention. Humans have been speaking for perhaps a hundred thousand years or more, but the earliest true writing appeared only around five thousand years ago, in Mesopotamia, the region between the Tigris and Euphrates rivers in what is now Iraq. Remarkably, writing seems to have been invented independently in at least three other places: Egypt, China and Mesoamerica. Most other writing systems in the world were developed from, or inspired by, one of these. The alphabet used to write English, for example, can be traced back through Latin and Greek to a script used by Phoenician traders around three thousand years ago, which was itself influenced by Egyptian signs."),
  ("B", "Writing in Mesopotamia did not begin as a way of recording language. It grew out of accounting. For thousands of years, people in the region had used small clay tokens of different shapes to represent goods such as sheep, grain and oil. Around 3500 BC, as cities such as Uruk grew and trade became more complex, officials began sealing these tokens inside hollow clay balls, pressing them into the outside surface first so that the contents could be checked without breaking the ball. Eventually, people realised that the marks on the outside made the tokens themselves unnecessary. This theory, proposed by the archaeologist Denise Schmandt-Besserat in the 1970s, is widely accepted, although some scholars believe it simplifies what was probably a gradual and complicated process."),
  ("C", "The next step was to draw signs on flat clay tablets with a pointed tool. The earliest tablets from Uruk, dating from around 3200 BC, are almost entirely economic records: lists of goods, workers and rations. The signs were pictures of objects, such as a head of grain or an ox, combined with symbols for numbers. Over time, scribes began to make the marks by pressing the end of a cut reed into the soft clay, producing wedge-shaped impressions. This script is known as cuneiform, from the Latin word for 'wedge'."),
  ("D", "The crucial development was the use of signs to represent sounds rather than objects. Scribes discovered that a sign could be used for its sound alone, much like a rebus puzzle in which a picture of a bee followed by a leaf might represent the word 'belief'. This allowed them to write names, grammatical endings and abstract ideas that could not easily be drawn. By around 2600 BC, cuneiform was being used to write literature, laws, letters and religious texts, including the Epic of Gilgamesh, one of the oldest surviving works of literature. Another famous text, the laws of King Hammurabi of Babylon, was carved on a tall stone pillar so that the rules could be seen by everyone in public."),
  ("E", "Learning cuneiform was difficult. The system used several hundred signs, many with more than one meaning, and scribes trained for years in special schools. Surviving school tablets show students copying lists of signs and model sentences, sometimes with the teacher's example on one side and the pupil's imperfect copy on the other. Literacy was therefore limited to a small professional class, who enjoyed considerable status and were employed by temples, palaces and wealthy merchants. Some scribes became important officials, and a few added their own names to the tablets they copied, giving us rare glimpses of individual lives from the ancient world."),
  ("F", "Cuneiform remained in use for more than three thousand years and was adapted to write many different languages across the Middle East. Its decline began in the first millennium BC, when alphabetic scripts, which used a small number of signs for individual sounds, spread across the region. Alphabets were much easier to learn, and they could be written with ink on materials such as parchment and papyrus. The last known cuneiform tablet dates from around 75 AD."),
  ("G", "For centuries afterwards, the script was forgotten, and it was only deciphered in the nineteenth century. A key role was played by a long inscription carved on a cliff at Behistun in Iran, which recorded the same text in three languages. By comparing them, scholars such as Henry Rawlinson were gradually able to read the ancient signs. Today, hundreds of thousands of clay tablets are held in museums around the world, and many have still not been translated, so the story of the world's first writing is still being uncovered."),
], [
  tfng([
    ("Writing was invented in only one place and spread from there.", "FALSE", "Paragraph A: invented independently in at least three other places."),
    ("Clay tokens were used to represent goods before writing existed.", "TRUE", "Paragraph B."),
    ("The earliest Uruk tablets contain mainly stories and poems.", "FALSE", "Paragraph C: almost entirely economic records."),
    ("Cuneiform signs were made with a metal tool.", "FALSE", "Paragraph C: a cut reed."),
    ("Scribes were paid more than soldiers.", "NOT GIVEN", "Paragraph E mentions status but not comparative pay."),
  ]),
  headings(["From counting objects to making marks", "Writing sounds as well as things", "A long education for a few", "Replaced by simpler systems",
            "The rediscovery of a lost script", "The arrival of paper"], [
    ("B", "i", "Paragraph B: tokens to marks."),
    ("D", "ii", "Paragraph D: signs used for sounds."),
    ("E", "iii", "Paragraph E: years of training; limited literacy."),
    ("F", "iv", "Paragraph F: alphabets."),
    ("G", "v", "Paragraph G: deciphered in the nineteenth century."),
  ]),
  complete([
    ("Officials sealed tokens inside hollow clay ______.", ["balls"], "Paragraph B."),
    ("The name 'cuneiform' comes from the Latin for ______.", ["wedge"], "Paragraph C."),
    ("A carving at ______ helped scholars decipher cuneiform.", ["Behistun"], "Paragraph G."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("Losing the Night", [
  ("A", "For almost all of human history, the night sky was dark enough to see thousands of stars and the band of the Milky Way. Today, around a third of humanity, including the majority of people in Europe and North America, can no longer see the Milky Way from where they live. The cause is light pollution: the excessive or poorly directed artificial light that spills into the sky and brightens it. Satellite measurements suggest that the area of the Earth's surface affected by artificial light at night grew by about two per cent a year between 2012 and 2016, and studies by citizen scientists counting visible stars suggest that the night sky may be getting brighter by as much as ten per cent a year."),
  ("B", "Much light pollution is simply wasted. Streetlights that send light upwards or sideways, illuminated advertising, empty office buildings left lit overnight and decorative lighting on bridges and monuments all contribute. One estimate suggests that around a third of outdoor lighting in the United States is wasted, costing billions of dollars and producing millions of tonnes of carbon dioxide each year. Much of this waste could be avoided with simple measures that would also save local governments money."),
  ("C", "The effects on wildlife can be severe. Many animals rely on natural light and darkness to regulate their behaviour. Newly hatched sea turtles find the ocean by moving towards the brightest horizon, which on a natural beach is the sky over the water; on beaches near towns, they often crawl inland towards streetlights instead, and many die. Migrating birds, which often navigate at night, can become disoriented by brightly lit buildings and collide with them. In North America alone, hundreds of millions of birds are estimated to die each year in collisions with buildings, many of them at night. Some cities now switch off decorative lighting on tall buildings during spring and autumn migration seasons, and studies suggest this can reduce bird deaths considerably."),
  ("D", "Insects are particularly affected. A single streetlight can attract and kill large numbers of moths and other insects, which circle it until they die of exhaustion or are eaten. Because insects pollinate plants and form the base of many food chains, scientists fear that artificial light may be contributing to the alarming declines in insect populations reported in many parts of the world. One study in Switzerland found that flowers in fields lit by streetlights received around sixty per cent fewer visits from night-time pollinators."),
  ("E", "Human health may also be at risk. Our bodies follow a daily rhythm, controlled partly by the hormone melatonin, which is released in darkness. Exposure to artificial light at night, especially light rich in blue wavelengths, suppresses melatonin and can disrupt sleep. Some studies have found links between night-time light exposure and conditions such as obesity and depression, although it is difficult to separate the effect of outdoor lighting from that of screens and other indoor light. Night-shift workers, who are regularly exposed to light during the hours when the body expects darkness, have been studied particularly closely for this reason."),
  ("F", "The switch to LED lighting has had mixed effects. LEDs are far more energy-efficient than older lamps, and they can be directed precisely where light is needed. However, because they are cheap to run, many cities have installed more lights or made them brighter. Many early LED streetlights also produced a harsh white light containing a high proportion of blue, which scatters more in the atmosphere and is particularly disruptive to wildlife. Newer designs use warmer colours, which are less harmful."),
  ("G", "Unlike many environmental problems, light pollution can be reduced quickly and cheaply. Shielding lights so that they point downwards, using warmer colours, dimming or switching off lights when they are not needed and using motion sensors can all make a significant difference. Several places have been certified as 'dark sky' areas, where lighting is carefully controlled, and some have found that the dark skies attract tourists who want to see the stars. France introduced national rules in 2018 requiring shops and offices to switch off outdoor lighting at night."),
], [
  matchinfo("ABCDEFG", [
    ("an example of animals heading in the wrong direction because of light", "C", "Sea turtles crawl towards streetlights."),
    ("a reference to a national law", "G", "France's 2018 rules."),
    ("a technology that has had both positive and negative effects", "F", "LED lighting."),
    ("an estimate of the financial cost of wasted light", "B", "Billions of dollars."),
    ("a difficulty in identifying the cause of health problems", "E", "Hard to separate outdoor lighting from screens."),
  ]),
  rmcq([
    ("According to paragraph A, studies counting visible stars suggest the sky", ["is getting darker", "may be brightening by up to 10% a year", "has not changed since 2012", "is brighter in Asia"], 1, "Paragraph A."),
    ("What did the Swiss study find?", ["Streetlights attract more bees.", "Lit fields had fewer night-time pollinator visits.", "Moths avoid streetlights.", "Flowers grew faster under lights."], 1, "Paragraph D."),
    ("Why is blue-rich light particularly harmful?", ["It uses more energy.", "It scatters more and disrupts wildlife.", "It is too dim.", "It is more expensive."], 1, "Paragraph F."),
    ("What benefit of dark sky areas is mentioned?", ["lower crime", "attracting tourists", "better crops", "cheaper electricity"], 1, "Paragraph G."),
  ]),
  complete([
    ("Birds often die in ______ with brightly lit buildings.", ["collisions"], "Paragraph C."),
    ("Light at night suppresses the hormone ______.", ["melatonin"], "Paragraph E."),
    ("Lights can be ______ so that they point downwards.", ["shielded", "shielding"], "Paragraph G."),
    ("Motion ______ can switch lights on only when needed.", ["sensors"], "Paragraph G."),
  ], words="ONE WORD ONLY"),
])

R3 = passage("The Wisdom of Crowds", [
  ("A", "In 1906, the British scientist Francis Galton visited a country fair where people were invited to guess the weight of an ox. Around eight hundred people took part, including farmers and butchers but also many with no particular knowledge of cattle. Galton, who had a low opinion of the intelligence of ordinary people, expected the guesses to be wildly inaccurate. Instead, when he calculated the median, the middle value of all the estimates, he found it was within one per cent of the true weight. The crowd, taken as a whole, had been more accurate than almost any individual expert. Galton published his findings in the scientific journal Nature, admitting with some surprise that the result was more creditable to democratic judgement than might have been expected."),
  ("B", "Galton's observation was popularised a century later by the journalist James Surowiecki in his book The Wisdom of Crowds. Surowiecki argued that, under the right conditions, large groups of people can make better judgements than even the most knowledgeable individuals. The explanation is statistical: each person's estimate contains some useful information and some error, and if the errors are random, they tend to cancel each other out when the estimates are combined. Someone who guesses too high is balanced by someone who guesses too low, so the average moves closer to the truth as the size of the group increases."),
  ("C", "The key phrase, however, is 'under the right conditions'. Surowiecki identified several requirements. The crowd must be diverse, so that people bring different information and perspectives. Its members must be independent, forming their own opinions rather than copying others. And there must be some way of combining individual judgements, such as taking an average or using a market. When these conditions are not met, crowds can be extremely unwise."),
  ("D", "Independence is particularly fragile. In a well-known experiment by the Swiss researcher Jan Lorenz and colleagues, participants answered factual questions, such as the number of murders in Switzerland in a particular year. When they were told what others had answered and given the chance to revise their estimates, their answers became more similar, but the accuracy of the group as a whole did not improve. Worse, participants became more confident in their answers, even though they were no more correct. Social influence, the researchers concluded, reduces the diversity on which crowd wisdom depends."),
  ("E", "Real-world examples of crowd failure are easy to find. Financial bubbles, in which the price of an asset rises far above any reasonable value, occur when investors buy because others are buying, rather than because of their own assessment. Online reviews can also be distorted: studies of rating websites have found that an early positive rating makes subsequent positive ratings more likely, regardless of quality, a phenomenon known as herding. Committees and meetings can suffer from a similar problem when junior members hesitate to disagree with senior colleagues, so that the first opinion expressed has a disproportionate influence on the final decision."),
  ("F", "Nonetheless, organisations have found many practical uses for collective intelligence. Prediction markets, in which people buy and sell contracts based on whether an event will happen, have often forecast election results and product launches more accurately than polls or experts. Some companies ask large numbers of employees to estimate sales figures and find that the average beats the official forecast. Researchers have even found that averaging two guesses made by the same person, at different times, can improve accuracy, a phenomenon sometimes called 'the crowd within'."),
  ("G", "The lesson is not that crowds are always right or that experts are unnecessary. Experts remain essential in areas that require specialised knowledge, and a crowd of uninformed people cannot produce information that none of them have. Rather, the research suggests that the way groups are organised matters enormously. Encouraging people to think independently, seeking out diverse views and avoiding pressure to agree can help groups reach better decisions, whether in a business meeting, a jury or a government."),
], [
  tfng([
    ("Galton expected the crowd's guesses to be accurate.", "NO", "Paragraph A: he expected them to be wildly inaccurate."),
    ("Surowiecki believed crowds are wiser than individuals in all circumstances.", "NO", "Paragraph B/C: only under the right conditions."),
    ("Diversity is one of the conditions for crowd wisdom.", "YES", "Paragraph C."),
    ("Prediction markets have never been more accurate than opinion polls.", "NO", "Paragraph F: they have often been more accurate."),
  ], yn=True),
  features("List of People", [("A", "Francis Galton"), ("B", "James Surowiecki"), ("C", "Jan Lorenz and colleagues")], [
    ("showed that learning others' answers made people more confident but not more accurate", "C", "Paragraph D."),
    ("found that the middle value of many guesses was very close to the truth", "A", "Paragraph A."),
    ("explained that individual errors tend to cancel out", "B", "Paragraph B."),
  ], "Match each statement with the correct person or people, A, B or C."),
  rmcq([
    ("In paragraph E, financial bubbles are given as an example of", ["expert advice", "people copying others", "independent thinking", "accurate forecasting"], 1, "Investors buy because others are buying."),
    ("What is 'herding' in online reviews?", ["fake reviews", "early ratings influencing later ones", "reviews written by experts", "reviews that are deleted"], 1, "Paragraph E."),
    ("The 'crowd within' refers to", ["averaging two guesses by one person", "asking employees to vote", "a group of experts", "an online forum"], 0, "Paragraph F."),
  ]),
  complete([
    ("Galton calculated the ______ of all the estimates.", ["median"], "Paragraph A."),
    ("Social ______ reduces the diversity crowds need.", ["influence"], "Paragraph D."),
    ("Some companies find that employees' average estimate beats the official ______.", ["forecast"], "Paragraph F."),
    ("A crowd of uninformed people cannot replace ______ in specialised areas.", ["experts"], "Paragraph G."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="The Invention of Writing · Losing the Night · The Wisdom of Crowds", passages=[R1, R2, R3])

WRITING = dict(title="Electricity Sources and Moving to Cities",
  t1={"prompt": "The line graph below shows the percentage of electricity produced from different sources in one country between 1990 and 2025.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "line", "title": "Electricity production by source (%)", "unit": "%", "x": ["1990", "1995", "2000", "2005", "2010", "2015", "2020", "2025"],
                "series": [{"name": "Coal", "values": [65, 60, 52, 45, 38, 24, 10, 4]}, {"name": "Gas", "values": [5, 15, 26, 32, 40, 38, 36, 30]},
                           {"name": "Nuclear", "values": [20, 21, 19, 18, 16, 18, 16, 14]}, {"name": "Renewables", "values": [2, 2, 3, 5, 8, 20, 38, 52]}]}},
  t2={"prompt": "In many countries, more and more people are moving from the countryside to live in cities.\n\nWhy is this happening? Is this a positive or negative development?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Music",
  p1={"topic": "music", "qs": ["What kind of music do you like?", "When do you usually listen to music?",
       "Have you ever learned to play a musical instrument?", "Do you like going to concerts?"]},
  p2={"card": "Describe a song or piece of music that is special to you.",
      "bullets": ["what it is", "when you first heard it", "how often you listen to it"], "explain": "and explain why it is special to you."},
  p3={"topic": "music in society", "qs": ["Why do you think music is important in people's lives?", "Should music be a compulsory subject at school?",
       "How has technology changed the way people listen to music?", "Is traditional music still popular among young people in your country?"]})

MOCK = mock(8, LISTENING, READING, WRITING, SPEAKING)
