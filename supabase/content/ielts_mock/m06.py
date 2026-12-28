from kit import *

P1 = part(1, "Booking a conference hotel", "You will hear a man phoning a hotel to book rooms for a conference.",
  {"A": "bf_emma", "B": "bm_george"}, {"A": "Receptionist", "B": "Caller"}, [
  ("A", "Good morning, the Harbour View Hotel. How may I help you?"),
  ("B", "Good morning. I'm organising a small conference for my company, and I'd like to book some rooms and a meeting room."),
  ("A", "Certainly. What dates are you looking at?"),
  ("B", "The second and third of March. People will arrive on the evening of the first."),
  ("A", "So three nights, from the first to the fourth. How many guests?"),
  ("B", "Eighteen. Most will want single rooms, but two couples are coming, so I need sixteen singles and two doubles."),
  ("A", "Let me check. Yes, we can do that. Our singles are eighty-five pounds a night, including breakfast, and the doubles are a hundred and twenty."),
  ("B", "Is there a discount for a group booking?"),
  ("A", "For groups of more than fifteen, we take ten per cent off the room price."),
  ("B", "Excellent. Now, the meeting room. We need space for about twenty people, with a projector."),
  ("A", "Our Lighthouse Room would be ideal. It seats up to thirty and has a projector and a sound system. It's on the top floor, so the views are lovely."),
  ("B", "And the cost?"),
  ("A", "It's two hundred pounds a day, which includes tea and coffee in the morning and afternoon."),
  ("B", "What about lunch?"),
  ("A", "We can serve a buffet lunch in the restaurant at fourteen pounds per person. Do any of your guests have special dietary requirements?"),
  ("B", "I know at least three are vegetarian, and one person can't eat nuts. I'll send you a full list nearer the time."),
  ("A", "That would be helpful. The latest we need it is a week before the conference."),
  ("B", "Fine. Is there parking?"),
  ("A", "We have a small car park, but I'd recommend your guests use the public car park on Dock Street, just behind the hotel. We can give them a voucher for reduced parking there."),
  ("B", "Great. And how far is the hotel from the station?"),
  ("A", "About ten minutes on foot. We also run a free shuttle bus every half hour."),
  ("B", "Perfect. Can I give you my details? My name is Robert Ashworth."),
  ("A", "Could you spell your surname?"),
  ("B", "A, S, H, W, O, R, T, H."),
  ("A", "And which company is it for?"),
  ("B", "Brightline Software."),
  ("A", "Thank you. To confirm the booking, we'll need a deposit of twenty per cent, which you can pay by bank transfer."),
], [form("Conference booking", [
  ("Number of guests: ______", ["18", "eighteen"], "'Eighteen.'"),
  ("Rooms: 16 singles and 2 ______", ["doubles", "double rooms", "double"], "'sixteen singles and two doubles'."),
  ("Single room: £______ per night, with breakfast", ["85", "eighty-five"], "'eighty-five pounds a night, including breakfast'."),
  ("Group discount: ______ % off room price", ["10", "ten"], "'we take ten per cent off'."),
  ("Meeting room: the ______ Room", ["Lighthouse"], "'Our Lighthouse Room'."),
  ("Meeting room is on the ______ floor", ["top"], "'It's on the top floor'."),
  ("Buffet lunch: £______ per person", ["14", "fourteen"], "'fourteen pounds per person'."),
  ("One guest cannot eat ______", ["nuts"], "'one person can't eat nuts'."),
  ("Parking: public car park in ______ Street", ["Dock"], "'the public car park on Dock Street'."),
  ("Company: ______ Software", ["Brightline"], "'Brightline Software.'"),
])])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 0, "w": 36, "h": 420, "name": "Park Road"}],
  "paths": [{"pts": [[36, 360], [560, 360]]}, {"pts": [[300, 360], [300, 60], [560, 60]]}, {"pts": [[300, 210], [100, 210]]}],
  "areas": [{"label": "Visitor centre", "x": 50, "y": 380, "w": 120, "h": 36}, {"label": "Lake", "x": 360, "y": 110, "w": 200, "h": 130},
            {"label": "Woods", "x": 60, "y": 20, "w": 200, "h": 150}],
  "blanks": [{"id": "A", "x": 190, "y": 320}, {"id": "B", "x": 450, "y": 320}, {"id": "C", "x": 550, "y": 400}, {"id": "D", "x": 120, "y": 250},
             {"id": "E", "x": 340, "y": 280}, {"id": "F", "x": 520, "y": 30}, {"id": "G", "x": 250, "y": 250}, {"id": "H", "x": 340, "y": 30}],
  "you": [110, 362]}

P2 = part(2, "Oakfield Wildlife Park", "You will hear a park ranger giving information to visitors at a wildlife park.",
  {"A": "am_michael"}, {"A": "Ranger"}, [
  ("A", "Welcome to Oakfield Wildlife Park, everybody. My name's Dan, and I'm one of the rangers. Before you set off, let me show you where some of the main attractions are on the map. We're just outside the visitor centre, in the bottom left-hand corner."),
  ("A", "The main path goes east from here, along the bottom of the park. The first thing you'll come to, on your left, is the butterfly house. It's kept at a tropical temperature, so you might want to take your coat off before you go in."),
  ("A", "Carry on along the main path and, just before it ends, you'll see the otter pool on the left. The otters are fed at two o'clock every day, and it's well worth watching."),
  ("A", "Now, about halfway along the main path, another path goes north, up towards the lake. If you take that path, you'll pass the bird hide on your right, between the path and the lake. It's a wooden hut where you can watch birds without disturbing them."),
  ("A", "From the same path, a little further up, a smaller path branches off to the left, towards the woods. At the very end of it, on the left-hand side, is the adventure playground for children."),
  ("A", "And if you go all the way to the top of the north path and turn right, you'll come to the picnic area, at the far end, in the top right-hand corner of the park."),
  ("A", "A few other things. The park was a farm until twenty years ago, and some of the old farm buildings are now used for our education programme. We're a charity, so the money from your tickets goes directly towards protecting local wildlife, especially the red squirrels, which we've been helping to breed here."),
  ("A", "Please keep dogs on a lead at all times, and don't feed any of the animals. The food we give them is carefully planned. Finally, the café in the visitor centre closes at four, but the park is open until six, and the last entry is at five."),
], [lmap("Oakfield Wildlife Park", MAP2, "ABCDEFGH", [
    ("Butterfly house", "A", "First on the left along the main path."),
    ("Otter pool", "B", "Just before the main path ends, on the left."),
    ("Bird hide", "E", "On the north path, on the right, between the path and the lake."),
    ("Adventure playground", "D", "At the very end of the smaller path, on the left."),
    ("Picnic area", "F", "Top of the north path, turn right, far end, top right corner."),
  ]),
  mcq([
    ("What does the ranger say about the butterfly house?", ["It is closed in winter.", "It is very warm inside.", "Children must be with an adult."], 1, "'It's kept at a tropical temperature'."),
    ("When are the otters fed?", ["at 12 o'clock", "at 2 o'clock", "at 4 o'clock"], 1, "'The otters are fed at two o'clock every day'."),
    ("What was the park before it opened?", ["a farm", "a forest", "a private garden"], 0, "'The park was a farm until twenty years ago'."),
    ("Ticket money is mainly used to", ["build new attractions", "protect local wildlife", "pay staff"], 1, "'goes directly towards protecting local wildlife'."),
    ("What is the latest time visitors can enter the park?", ["4 pm", "5 pm", "6 pm"], 1, "'the last entry is at five'."),
  ]),
])

P3 = part(3, "A documentary on food waste", "You will hear two media students, Nadia and Tom, discussing a short documentary they are making about food waste.",
  {"A": "bf_isabella", "B": "bm_lewis"}, {"A": "Nadia", "B": "Tom"}, [
  ("A", "Tom, we need to finalise the plan for our documentary on food waste. Have you watched the footage from the supermarket?"),
  ("B", "Yes. It's good, but I think we should cut most of the interview with the manager. He didn't really say anything interesting."),
  ("A", "I agree. He was very careful about what he said. The interview with the farmer was much stronger. I didn't realise how much food is wasted before it even leaves the farm."),
  ("B", "Because supermarkets reject vegetables that are the wrong shape or size. That surprised me too. I think it should be the opening of the film."),
  ("A", "Good idea. It grabs attention straight away. What about the statistics? Should we use a lot of them?"),
  ("B", "Some, but our tutor said audiences remember stories better than numbers. Maybe just two or three key figures, shown as simple graphics."),
  ("A", "Okay. And music? I found some free music online."),
  ("B", "We need to check the licence carefully. Last year, a group lost marks because they used music they didn't have permission for."),
  ("A", "Right. Now, we also need to decide which of the solutions to feature. We've filmed five organisations."),
  ("B", "Let's go through them. The community fridge in the town centre?"),
  ("A", "I loved that one, but the footage is quite dark, because we filmed in the evening. We might have to use only a short clip."),
  ("B", "Then the app that sells surplus food from restaurants cheaply. That's a great idea, but there wasn't much to film; it's just people looking at phones."),
  ("A", "True. The school canteen project was more visual. The children weighing the food they threw away was brilliant."),
  ("B", "And it had a clear result: waste went down by forty per cent in a year. That's a strong ending."),
  ("A", "What about the food bank?"),
  ("B", "Hmm. The volunteers didn't want to be filmed, so we only have shots of the building. We'd need to explain it with a voice-over."),
  ("A", "And the restaurant that cooks only with ingredients other places would throw away?"),
  ("B", "The chef was brilliant on camera, but she spoke for so long that we'll need to edit her interview a lot."),
], [mcq([
    ("Why do they decide to cut the supermarket manager's interview?", ["The sound quality was poor.", "It was not interesting.", "He asked them to remove it."], 1, "'He didn't really say anything interesting.'"),
    ("What surprised both students?", ["how much food is wasted on farms", "how cheap vegetables are", "how much supermarkets donate"], 0, "Food wasted before it leaves the farm."),
    ("What will they use at the start of the film?", ["statistics", "the farmer's interview", "music"], 1, "'I think it should be the opening of the film.'"),
    ("Why does Tom suggest using only a few statistics?", ["They are not reliable.", "People remember stories better.", "They take too long to explain."], 1, "'audiences remember stories better than numbers'."),
    ("What warning does Tom give about music?", ["It might be too loud.", "They need permission to use it.", "It costs too much."], 1, "Check the licence; another group lost marks."),
  ]),
  match("Comments", [("A", "the images are not clear enough"), ("B", "there is little to show visually"), ("C", "provides a good conclusion"),
                     ("D", "will need a narrator to explain"), ("E", "needs a lot of editing"), ("F", "was filmed without permission")], [
    ("community fridge", "A", "'the footage is quite dark'."),
    ("food app", "B", "'there wasn't much to film'."),
    ("school canteen project", "C", "'That's a strong ending.'"),
    ("food bank", "D", "'We'd need to explain it with a voice-over.'"),
    ("restaurant", "E", "'we'll need to edit her interview a lot'."),
  ], "What do the students say about the footage of each organisation? Choose FIVE answers from the box and write the correct letter, A–F."),
])

P4 = part(4, "The history of timekeeping", "You will hear part of a history lecture about how people have measured time.",
  {"A": "bf_emma"}, {"A": "Lecturer"}, [
  ("A", "Today I'm going to talk about the history of timekeeping, from the earliest devices to the atomic clocks that control our phones and computers today."),
  ("A", "The earliest way of measuring time was, of course, the sun. As early as three and a half thousand years ago, the Egyptians used sundials, which show the time by the position of a shadow. Sundials were simple and reliable, but they had an obvious weakness: they didn't work at night or on cloudy days."),
  ("A", "To solve this, people developed water clocks, which measured time by the steady flow of water from one container into another. The Greeks called them clepsydras, meaning 'water thieves'. They were used in law courts in Athens to limit the length of speeches."),
  ("A", "Mechanical clocks appeared in Europe in the late thirteenth century, mostly in monasteries and church towers, where they rang bells to call monks to prayer. In fact, the word 'clock' comes from an old word for bell. These early clocks were not very accurate. They could lose or gain as much as fifteen minutes a day, so they had to be reset regularly using a sundial."),
  ("A", "A major improvement came in sixteen fifty-six, when the Dutch scientist Christiaan Huygens built the first pendulum clock, based on the discovery that a pendulum takes the same time to swing regardless of how far it swings. This reduced errors to less than a minute a day."),
  ("A", "The next great challenge was at sea. Sailors could work out their position north or south quite easily from the sun and stars, but to calculate how far east or west they were, they needed to know the exact time. Pendulum clocks didn't work on a moving ship. The British government offered a large prize for a solution, and it was eventually won by a carpenter called John Harrison, who spent more than forty years building a series of extremely accurate sea clocks."),
  ("A", "In the nineteenth century, the spread of railways created a new problem. Each town kept its own local time, based on the sun, so that clocks in Bristol were about ten minutes behind London. This made timetables confusing, and so railway companies introduced a standard time across the country. Time zones for the whole world were agreed at a conference in eighteen eighty-four."),
  ("A", "Today, the most accurate clocks are atomic clocks, which measure the vibrations of atoms. The best of them would lose less than one second in several billion years. They are essential for satellite navigation, which depends on extremely precise timing to calculate positions."),
], [form("History of timekeeping", [
  ("Sundials did not work at night or when it was ______.", ["cloudy"], "'they didn't work at night or on cloudy days'."),
  ("Water clocks were used in Athens to limit ______ in court.", ["speeches"], "'to limit the length of speeches'."),
  ("Early mechanical clocks rang ______ for prayer.", ["bells"], "'they rang bells to call monks to prayer'."),
  ("Early clocks were reset using a ______.", ["sundial"], "'reset regularly using a sundial'."),
  ("Huygens built the first ______ clock.", ["pendulum"], "'the first pendulum clock'."),
  ("At sea, exact time was needed to find position east or ______.", ["west"], "'how far east or west they were'."),
  ("John Harrison worked as a ______.", ["carpenter"], "'a carpenter called John Harrison'."),
  ("Railways led to a ______ time across the country.", ["standard"], "'introduced a standard time across the country'."),
  ("World time zones were agreed at a ______ in 1884.", ["conference"], "'agreed at a conference in eighteen eighty-four'."),
  ("Atomic clocks are essential for satellite ______.", ["navigation"], "'essential for satellite navigation'."),
], kind="notes", words="ONE WORD ONLY")])

LISTENING = dict(title="A Conference Hotel, a Wildlife Park, a Food Waste Film and Timekeeping", parts=[P1, P2, P3, P4])

R1 = passage("London's Great Stink", [
  ("A", "In the summer of 1858, London experienced an unusually hot spell, and the River Thames, which ran through the heart of the city, began to smell so badly that the period became known as the Great Stink. For decades, the river had been used as an open sewer. The population of London had more than doubled in the first half of the nineteenth century, to around two and a half million, and the waste of all these people, along with that of factories, slaughterhouses and tanneries, flowed into the Thames, often through small rivers that had been covered over and turned into drains. The spread of the flushing toilet, which became fashionable among wealthier households in the 1840s, made the problem worse, since waste that had previously been collected from cesspits and sold to farmers as fertiliser now flowed directly into the river."),
  ("B", "The smell was so overpowering that the Houses of Parliament, which stand beside the river, were almost unusable. Curtains soaked in lime were hung in the windows in an attempt to block the odour, and there was serious discussion of moving Parliament out of London altogether. Yet the smell itself was not the most dangerous aspect of the situation. The river also supplied drinking water to many Londoners, and the city had suffered a series of deadly outbreaks of cholera, a disease that kills by causing extreme dehydration. An epidemic in 1853–54 had killed more than ten thousand people. Newspapers published cartoons showing the river as a monster, and the satirical magazine Punch printed drawings of Death rowing a boat along the Thames."),
  ("C", "At the time, most doctors believed that cholera and other diseases were caused by 'miasma', or bad air, rising from rotting matter. This theory had one useful consequence: because the smell of the Thames was believed to be deadly in itself, Parliament was finally persuaded to act. However, a few people had already begun to question the miasma theory. In 1854, the doctor John Snow had carefully mapped the cases of cholera in the Soho area of London and showed that they were concentrated around a single water pump in Broad Street. When the handle of the pump was removed, the outbreak declined. Snow argued that cholera was spread through contaminated water, but his ideas were not widely accepted until after his death."),
  ("D", "The task of solving London's sewage problem was given to Joseph Bazalgette, the chief engineer of the Metropolitan Board of Works. His plan was enormous in scale. He designed a network of around 1,800 kilometres of street sewers, feeding into 132 kilometres of large main sewers built of brick. These intercepting sewers ran parallel to the river and carried the waste eastward, away from the centre, to outfalls downstream, where it was released into the Thames at high tide so that it would be carried out to sea. Pumping stations, some of them built in an elaborate decorative style, lifted the sewage where the ground was too flat for it to flow naturally."),
  ("E", "Bazalgette was known for his careful calculations. When deciding how wide to make the main sewers, he worked out the size required for the existing population and then doubled it, reasoning that the work would only be done once and that London would continue to grow. This decision proved remarkably far-sighted: the sewers coped with London's expansion for well over a century and are still in use today. Bazalgette also insisted on the use of a new, stronger type of cement for the brickwork, and he introduced strict testing of every batch delivered to the building sites. Part of the system was also hidden beneath new embankments along the river, which provided space for roads, gardens and, later, an underground railway line."),
  ("F", "The construction was completed in stages between 1859 and 1875 and used more than 300 million bricks. Its effect on public health was dramatic. Cholera outbreaks in the areas served by the new sewers stopped almost completely, although an outbreak in 1866 hit a part of east London that had not yet been connected, which helped to convince many doubters that water, not air, was the source of infection."),
  ("G", "Today, Bazalgette's system is struggling. It was designed to carry both sewage and rainwater, and when heavy rain fills it, the excess flows directly into the Thames, as it was intended to. With London's population now around nine million, this happens dozens of times a year. A new 'super sewer', the Thames Tideway Tunnel, has been built beneath the river to capture this overflow, and opened in 2025, more than 150 years after Bazalgette's work began."),
], [
  tfng([
    ("London's population doubled between 1800 and 1850.", "TRUE", "Paragraph A: 'more than doubled in the first half of the nineteenth century'."),
    ("Parliament was moved out of London during the Great Stink.", "FALSE", "Paragraph B: it was only discussed."),
    ("The cholera epidemic of 1853–54 killed over ten thousand people.", "TRUE", "Paragraph B."),
    ("John Snow's ideas were accepted immediately by other doctors.", "FALSE", "Paragraph C: 'not widely accepted until after his death'."),
    ("The pumping stations were designed by Bazalgette himself.", "NOT GIVEN", "Paragraph D mentions their style but not who designed them."),
  ]),
  matchinfo("ABCDEFG", [
    ("an engineer's decision to plan for future growth", "E", "Doubling the size of the sewers."),
    ("a modern project to deal with overflow", "G", "The Thames Tideway Tunnel."),
    ("a medical investigation that used a map", "C", "Snow mapped cholera cases."),
    ("an event that supported a new theory of disease", "F", "The 1866 outbreak in an unconnected area."),
  ]),
  complete([
    ("Curtains soaked in ______ were used to block the smell.", ["lime"], "Paragraph B."),
    ("Doctors believed diseases came from bad air, called ______.", ["miasma"], "Paragraph C."),
    ("The main sewers were built of ______.", ["brick", "bricks"], "Paragraph D."),
    ("Sewage was released at high ______.", ["tide"], "Paragraph D."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("Why Do We Yawn?", [
  ("A", "Yawning is one of the most common human behaviours. We yawn when we are tired, when we are bored and, most mysteriously, when we see someone else yawn. It begins remarkably early in life: ultrasound scans show that babies yawn in the womb from about eleven weeks after conception. Most vertebrates yawn, including fish, birds, reptiles and other mammals, which suggests the behaviour has a long evolutionary history. A typical yawn lasts about six seconds, and the heart rate can rise by as much as thirty per cent during it. Yet, despite how familiar it is, scientists still disagree about what yawning is actually for."),
  ("B", "The oldest explanation is that yawning increases the amount of oxygen in the blood. This seems intuitive, since a yawn involves taking a long, deep breath. However, the theory has not survived testing. In experiments conducted by the psychologist Robert Provine in the 1980s, volunteers who breathed air with extra oxygen did not yawn less, and those who breathed air with extra carbon dioxide did not yawn more. Exercise, which increases breathing, also had no effect on how often people yawned."),
  ("C", "A more recent theory proposes that yawning helps to cool the brain. The brain works best within a narrow temperature range, and the deep intake of air during a yawn, combined with the stretching of the jaw, which increases blood flow to the head, may help to lower its temperature. In support of this idea, the psychologist Andrew Gallup found that people yawned less when they held a cold pack against their forehead than when they held a warm one. In another study, people were more likely to yawn in spring and summer than in winter, when the air is cool enough to make yawning unnecessary, though not on extremely hot days, when the outside air is too warm to have a cooling effect."),
  ("D", "Other researchers believe that yawning is linked to changes in alertness. People often yawn before going to sleep and after waking up, and also before activities that require concentration. Athletes frequently yawn before a race, and parachutists before a jump, even though they are clearly not bored or sleepy. On this view, a yawn is a way of increasing arousal and preparing the body for a change in state, although it is not clear how it would achieve this. Some researchers have noted that the stretching involved in a yawn resembles the stretching that many animals perform after resting, and they suggest the two behaviours may be closely related."),
  ("E", "The most intriguing aspect of yawning is that it is contagious. Around half of adults yawn after watching someone else do so, and simply reading or thinking about yawning can be enough. Contagious yawning does not appear in children until around the age of four or five, at about the same time as they develop the ability to understand other people's thoughts and feelings. For this reason, many researchers believe that contagious yawning is connected with empathy. Studies have found that people are more likely to catch yawns from family members and friends than from strangers, and that people who score highly on tests of empathy tend to be more susceptible."),
  ("F", "Contagious yawning has also been observed in some animals, including chimpanzees, bonobos and dogs. In one experiment, dogs yawned after watching their owners yawn more often than after watching a stranger. However, some scientists warn against drawing firm conclusions. The empathy link has not been found in every study, and a large study at Duke University in 2014 found that age was a better predictor of contagious yawning than empathy, with older people less likely to catch yawns. Even so, age explained only a small part of the differences between individuals, leaving most of the variation unexplained."),
  ("G", "Perhaps the answer is that yawning has more than one function, or that its original purpose has been adapted for new uses as social animals evolved. What is certain is that the humble yawn continues to fascinate researchers, and it may yet reveal important information about the brain. Some scientists have suggested that unusual patterns of yawning could even help doctors to detect certain neurological conditions."),
], [
  headings(["A widespread but puzzling behaviour", "A popular idea that failed in experiments", "Keeping the brain at the right temperature",
            "Preparing for action", "Linked to understanding others", "Doubts about the evidence from animals and age", "How to stop yourself yawning", "Several functions and future uses"], [
    ("B", "ii", "Paragraph B: the oxygen theory did not survive testing."),
    ("C", "iii", "Paragraph C: brain cooling."),
    ("D", "iv", "Paragraph D: athletes and parachutists."),
    ("E", "v", "Paragraph E: empathy."),
    ("F", "vi", "Paragraph F: warnings and the Duke study."),
    ("G", "viii", "Paragraph G: more than one function; detecting conditions."),
  ]),
  features("List of Researchers", [("A", "Robert Provine"), ("B", "Andrew Gallup"), ("C", "researchers at Duke University")], [
    ("Changing the air people breathe does not affect yawning.", "A", "Paragraph B."),
    ("A cold object on the head reduced yawning.", "B", "Paragraph C."),
    ("Age matters more than empathy for catching yawns.", "C", "Paragraph F."),
  ], "Match each finding with the correct researcher or researchers, A, B or C."),
  rmcq([
    ("According to paragraph C, people yawn less on very hot days because", ["they sleep more", "the air cannot cool the brain", "they drink more water", "they are less tired"], 1, "Outside air is too warm to have a cooling effect."),
    ("Children begin to catch yawns at around the same age as they", ["start school", "understand other people's feelings", "learn to read", "stop sleeping in the day"], 1, "Paragraph E."),
    ("In the experiment with dogs, the dogs yawned more after watching", ["other dogs", "strangers", "their owners", "videos"], 2, "Paragraph F."),
    ("What does the writer suggest yawning might be used for in the future?", ["improving sports performance", "identifying some medical conditions", "training animals", "measuring empathy in children"], 1, "Paragraph G."),
  ]),
])

R3 = passage("The Four-Day Week", [
  ("A", "The idea that people should work fewer hours is not new. In 1930, the economist John Maynard Keynes predicted that, thanks to technological progress, his grandchildren would work only fifteen hours a week. That prediction has not come true: in most wealthy countries, the standard working week has remained at around forty hours for decades. Recently, however, interest in shorter working time has grown rapidly, and the four-day week, in which employees work four days instead of five without any loss of pay, has moved from the margins to the mainstream of debate. Several large companies, as well as public bodies, have experimented with the idea, and opinion polls in a number of countries suggest that a majority of workers would welcome it."),
  ("B", "Much of this interest stems from a series of large trials. The most widely reported took place in the United Kingdom in 2022, when sixty-one companies, employing around 2,900 people, reduced working hours by an average of twenty per cent for six months while keeping salaries the same. The organisers reported that revenue stayed broadly stable, that the number of staff leaving fell sharply, and that employees reported less stress, better sleep and more time for family and hobbies. At the end of the trial, fifty-six of the companies decided to continue with the four-day week, and eighteen made it permanent."),
  ("C", "How can companies produce the same amount in less time? Supporters point out that a great deal of time at work is not productive. Long meetings, constant emails and interruptions mean that many employees are genuinely focused for only a few hours each day. When time is limited, they argue, people prioritise more carefully, cut unnecessary tasks and work more efficiently. Some companies in the trials shortened meetings to thirty minutes, introduced periods of the day when no messages were sent, and used technology to automate routine tasks. A New Zealand company that adopted the four-day week in 2018 became one of the earliest well-known examples, after reporting that staff completed the same amount of work while feeling more committed to the business."),
  ("D", "Critics, however, urge caution. The companies that took part in the trials volunteered to do so, and many were small businesses in sectors such as marketing, technology and finance, where work is relatively easy to reorganise. It is much harder to see how the model would work in hospitals, schools, shops or factories, where staff need to be present to provide a service or operate machinery. In such sectors, a four-day week might simply require hiring more people, which would raise costs. Critics also note that the results were largely based on what employees and managers reported, rather than on independent measurements of productivity."),
  ("E", "There are also questions about how the extra day off would be used. Some employees in trials reported that they spent it on childcare or housework, which raises the question of whether the benefits are evenly shared. Others found that compressing the same work into four days made those days more intense and tiring. Some economists worry that if the four-day week spreads mainly among well-paid office workers, it could increase inequality between them and workers in other jobs. There is also the practical question of customers: a business that closes on Fridays may lose clients to competitors who remain open."),
  ("F", "Governments have responded in different ways. Iceland conducted public-sector trials between 2015 and 2019, and the majority of the country's workers now have the right to shorter hours. Belgium has given employees the right to work their normal hours over four days rather than five, which is not the same as reducing hours. Spain has funded a pilot programme for small companies. In other countries, the debate remains at the stage of discussion, with business organisations generally sceptical and trade unions generally supportive."),
  ("G", "Ultimately, the four-day week may be best seen not as a single model but as part of a broader rethinking of work. The pandemic showed that many jobs could be done in different ways and at different times, and employees are increasingly asking whether long hours are really necessary. Whether or not Keynes's fifteen-hour week ever arrives, the question of how to share the benefits of rising productivity between more income and more free time is likely to be one of the central economic debates of the coming decades."),
], [
  tfng([
    ("Keynes's prediction about working hours has proved correct.", "NO", "Paragraph A: 'That prediction has not come true'."),
    ("Most companies in the UK trial chose to continue the four-day week.", "YES", "Paragraph B: fifty-six of sixty-one."),
    ("The UK trial included many large manufacturing companies.", "NO", "Paragraph D: many were small businesses in sectors like marketing and technology."),
    ("The trial results relied mainly on independent measurements of output.", "NO", "Paragraph D: largely based on what employees and managers reported."),
    ("Workers in Iceland now earn more than before the trials.", "NOT GIVEN", "Paragraph F does not mention earnings."),
  ], yn=True),
  rmcq([
    ("According to supporters, people work more efficiently with less time because they", ["are paid more", "prioritise better", "work at home", "take fewer holidays"], 1, "Paragraph C."),
    ("Why might the four-day week be difficult in hospitals?", ["Staff must be physically present.", "Patients prefer five-day weeks.", "Doctors earn too much.", "Hospitals use old technology."], 0, "Paragraph D."),
    ("What concern is raised in paragraph E?", ["The extra day might be spent on unpaid work.", "Employees might become lazy.", "Companies might lose customers.", "Schools would close on Fridays."], 0, "Childcare or housework."),
    ("Belgium's policy differs from a true four-day week because", ["it only applies to the public sector", "hours are not reduced", "it is only a trial", "it reduces pay"], 1, "Paragraph F: 'not the same as reducing hours'."),
  ]),
  complete([
    ("In the UK trial, working hours fell by about ______ per cent.", ["20", "twenty"], "Paragraph B."),
    ("Some firms limited meetings to ______ minutes.", ["30", "thirty"], "Paragraph C."),
    ("Some workers found that four longer days were more ______.", ["intense", "tiring"], "Paragraph E."),
    ("Business organisations tend to be ______ about the idea.", ["sceptical", "skeptical"], "Paragraph F."),
    ("Trade unions are generally ______.", ["supportive"], "Paragraph F."),
  ], words="ONE WORD AND/OR A NUMBER", what="summary"),
])

READING = dict(title="London's Great Stink · Why Do We Yawn? · The Four-Day Week", passages=[R1, R2, R3])

WRITING = dict(title="A Village Then and Now and Children's Screen Time",
  t1={"prompt": "The maps below show the village of Millbrook in 1995 and today.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "map", "title": "Millbrook village", "maps": [
        {"title": "1995", "roads": [{"x": 0, "y": 45, "w": 100, "h": 7, "name": "Main Road"}, {"x": 46, "y": 0, "w": 6, "h": 45}],
         "items": [{"label": "Farmland", "x": 4, "y": 4, "w": 38, "h": 36}, {"label": "Post office", "x": 56, "y": 10, "w": 20, "h": 14},
                   {"label": "Shop", "x": 78, "y": 10, "w": 18, "h": 14}, {"label": "Houses", "x": 56, "y": 28, "w": 40, "h": 13},
                   {"label": "School", "x": 6, "y": 58, "w": 26, "h": 18}, {"label": "Woods", "x": 40, "y": 58, "w": 56, "h": 36}]},
        {"title": "Today", "roads": [{"x": 0, "y": 45, "w": 100, "h": 7, "name": "Main Road"}, {"x": 46, "y": 0, "w": 6, "h": 96}],
         "items": [{"label": "Housing estate", "x": 4, "y": 4, "w": 38, "h": 36}, {"label": "Café", "x": 56, "y": 10, "w": 20, "h": 14},
                   {"label": "Supermarket", "x": 78, "y": 10, "w": 18, "h": 14}, {"label": "Houses", "x": 56, "y": 28, "w": 40, "h": 13},
                   {"label": "School (extended)", "x": 4, "y": 58, "w": 38, "h": 18}, {"label": "Car park", "x": 4, "y": 80, "w": 38, "h": 14},
                   {"label": "Park", "x": 56, "y": 58, "w": 40, "h": 36}]}]}},
  t2={"prompt": "Children today spend more time using screens such as phones, tablets and computers than ever before.\n\nIs this a positive or negative development?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Food and Cooking",
  p1={"topic": "food", "qs": ["What kind of food do you enjoy eating?", "Do you often cook for yourself?",
       "Is there any food you disliked as a child but like now?", "Do you prefer eating at home or eating out?"]},
  p2={"card": "Describe a meal that you remember well.",
      "bullets": ["where you had it", "who you were with", "what you ate"], "explain": "and explain why this meal was memorable."},
  p3={"topic": "food and culture", "qs": ["How important is food in your culture's celebrations?", "Why do you think fast food is so popular?",
       "Should schools teach children how to cook?", "How might the way we eat change in the future?"]})

MOCK = mock(6, LISTENING, READING, WRITING, SPEAKING)
