from kit import *

P1 = part(1, "Ordering a celebration cake", "You will hear a man phoning a bakery to order a cake.",
  {"A": "bf_emma", "B": "am_michael"}, {"A": "Baker", "B": "Customer"}, [
  ("A", "Good morning, Crumbs Bakery. How can I help?"),
  ("B", "Hi. I'd like to order a cake for my daughter's graduation party."),
  ("A", "How lovely. When is the party?"),
  ("B", "Saturday the twenty-first of June. Could I collect the cake the day before, on Friday the twentieth?"),
  ("A", "Of course. Now, how many people will it need to feed?"),
  ("B", "About fifty."),
  ("A", "Then I'd suggest a two-tier cake. A single layer that size would be very difficult to transport."),
  ("B", "Okay, two tiers it is. What flavours do you have?"),
  ("A", "Our most popular are chocolate, lemon and carrot cake. We can also make each tier a different flavour."),
  ("B", "That's a nice idea. Chocolate for the bottom and lemon for the top, please."),
  ("A", "Lovely. And for the icing, we usually recommend buttercream, but some people prefer a smoother finish."),
  ("B", "Buttercream is fine. My daughter's university colours are green and gold, so could the decorations be in those colours?"),
  ("A", "Certainly. Would you like any writing on the cake?"),
  ("B", "Yes, 'Congratulations, Maya'. That's M, A, Y, A."),
  ("A", "Lovely. We can also add a small figure of a graduate in a cap, made of sugar, for an extra eight pounds."),
  ("B", "Oh, she'd like that. Yes, please."),
  ("A", "Does anyone have allergies we should know about?"),
  ("B", "A couple of guests can't eat nuts, so please make sure there are none."),
  ("A", "No problem. We'll make it in a nut-free area. Now, the price. A two-tier cake for fifty people is ninety-five pounds, plus eight for the figure, so a hundred and three pounds altogether."),
  ("B", "That's fine. Do you deliver?"),
  ("A", "We do, for ten pounds within the city, but since you're collecting it, that won't apply. We're open until five thirty on Fridays."),
  ("B", "I'll come after work, around five. Can I pay when I collect it?"),
  ("A", "We'll need a deposit of thirty pounds now to start the order, and the rest when you collect. Can I take your name and number?"),
  ("B", "It's Daniel Osei. O, S, E, I. My number is oh seven four two two, nine one six, three five oh."),
  ("A", "Thank you. Please bring a flat box or a large tray in your car, as the cake needs to stay level."),
], [form("Crumbs Bakery — cake order", [
  ("Occasion: ______ party", ["graduation"], "'my daughter's graduation party'."),
  ("Collection: Friday ______ June", ["20th", "20", "twentieth"], "Party on Saturday 21st; collect on the Friday."),
  ("Number of people: ______", ["50", "fifty"], "'About fifty.'"),
  ("Top tier flavour: ______", ["lemon"], "'lemon for the top'."),
  ("Icing: ______", ["buttercream"], "'Buttercream is fine.'"),
  ("Colours: green and ______", ["gold"], "'green and gold'."),
  ("Extra decoration: a sugar ______ of a graduate", ["figure"], "'a small figure of a graduate'."),
  ("Total price: £______", ["103", "one hundred and three", "a hundred and three"], "'a hundred and three pounds altogether'."),
  ("Deposit: £______", ["30", "thirty"], "'a deposit of thirty pounds'."),
  ("Customer should bring a flat box or a large ______", ["tray"], "'a flat box or a large tray'."),
])])

P2 = part(2, "The Harvest Food Festival", "You will hear a radio presenter giving information about a local food festival.",
  {"A": "bm_lewis"}, {"A": "Presenter"}, [
  ("A", "It's that time of year again: the Harvest Food Festival returns to Victoria Park next weekend, from Friday to Sunday. This is the festival's twentieth year, and the organisers have planned their biggest programme yet, with more than a hundred and fifty stalls."),
  ("A", "Let me run through the highlights. On Friday evening, the festival opens with a night market, with street food from around the world and live music until ten. It's especially popular with young people, so expect crowds."),
  ("A", "Saturday is the main day. In the morning, there's the famous cheese competition, where producers from across the region compete for the gold medal. In the afternoon, the main stage hosts cooking demonstrations by well-known chefs. This year, the headline chef is Rosa Martínez, who'll be showing how to cook with seasonal vegetables."),
  ("A", "On Sunday, the focus is on families. There'll be a children's cooking tent, where kids can make their own pizzas, and a farm animal area where they can meet sheep, goats and pigs. Sunday afternoon also features the bread-baking final, a competition for amateur bakers, which has become one of the most popular events."),
  ("A", "Throughout the weekend, there's a 'zero waste' zone, where you can learn how to use leftovers and reduce food waste at home. Workshops run every hour, and they're free, but places are limited, so sign up at the information tent."),
  ("A", "Now for some practical information. Tickets are eight pounds for adults, and children under twelve go free. If you buy online before Thursday, you'll save two pounds. Many stalls only accept cards this year, so you may not need cash, but there are cash machines near the main gate just in case."),
  ("A", "Parking near the park is very limited, so the organisers strongly recommend using public transport. Extra buses will run from the train station every fifteen minutes. And this year, for the first time, visitors are being encouraged to bring their own cups and containers. Stallholders will offer a discount to anyone who does, as part of the festival's effort to cut plastic waste."),
], [match("Days", [("A", "Friday"), ("B", "Saturday"), ("C", "Sunday"), ("D", "every day")], [
    ("night market", "A", "'On Friday evening, the festival opens with a night market'."),
    ("cheese competition", "B", "'Saturday ... In the morning, there's the famous cheese competition'."),
    ("children's cooking tent", "C", "'On Sunday ... a children's cooking tent'."),
    ("bread-baking final", "C", "'Sunday afternoon also features the bread-baking final'."),
    ("zero waste workshops", "D", "'Throughout the weekend ... Workshops run every hour'."),
  ], "On which day can visitors see each event? Write the correct letter, A–D. You may use any letter more than once."),
  mcq([
    ("How many times has the festival been held?", ["10", "15", "20"], 2, "'This is the festival's twentieth year'."),
    ("Rosa Martínez will demonstrate how to cook with", ["seasonal vegetables", "local cheese", "fresh fish"], 0, "'how to cook with seasonal vegetables'."),
    ("How can visitors save money on tickets?", ["by arriving early", "by buying online before Thursday", "by coming on Sunday"], 1, "'If you buy online before Thursday, you'll save two pounds.'"),
    ("What is said about payment at the stalls?", ["Only cash is accepted.", "Many stalls take cards only.", "There are no cash machines."], 1, "'Many stalls only accept cards this year'."),
    ("Visitors who bring their own cups will", ["get a discount", "receive a free gift", "enter a prize draw"], 0, "'Stallholders will offer a discount to anyone who does'."),
  ]),
])

P3 = part(3, "Colour in hospital design", "You will hear two architecture students, Hassan and Chloe, discussing a project on hospital design with their tutor.",
  {"A": "bm_george", "B": "bf_isabella", "C": "af_heart"}, {"A": "Hassan", "B": "Chloe", "C": "Tutor"}, [
  ("C", "So, you're looking at the use of colour in hospital design. What have you found so far?"),
  ("A", "Well, the first thing is that there's much less solid evidence than we expected. A lot of claims about colour, for example that blue is calming, are repeated everywhere, but the research behind them is often weak."),
  ("B", "Many of the studies are very small, or they were done in laboratories rather than real hospitals. People might react quite differently when they're actually ill."),
  ("C", "That's an important point to make in your report. What do the better studies suggest?"),
  ("B", "That contrast matters more than particular colours. For older patients, especially those with poor eyesight or dementia, strong contrast between floors, walls and doors helps them find their way and reduces falls."),
  ("A", "And another finding is that patients prefer rooms with views of nature, or at least images of nature, to rooms that are just painted in so-called calming colours."),
  ("C", "Good. So how will you apply this to your own design for the children's ward?"),
  ("A", "We're planning to give each area a different colour theme, so that children can find their way more easily. For example, the play area would be yellow."),
  ("B", "We also want to involve children in choosing the artwork. There's a hospital in Sweden where they did that, and the children felt much more at home."),
  ("C", "That sounds interesting. Now, you mentioned you'd looked at five hospitals as case studies. Can you summarise what you found?"),
  ("A", "Sure. The first, in Copenhagen, uses very bright colours everywhere. Staff told us that it looked exciting at first, but some found it tiring after long shifts."),
  ("B", "The Melbourne hospital uses mostly natural materials, wood and stone, with very little added colour. Patients rated it highly for feeling calm."),
  ("A", "In the Leeds hospital, the colour scheme was chosen by a panel of patients. That was unusual, and it was very popular, although it took a long time to agree."),
  ("B", "The Singapore hospital has gardens on every floor, so plants provide most of the colour. That had the biggest effect on how long patients stayed, which was shorter than average."),
  ("A", "And finally, the hospital in Toronto. It was designed fifteen years ago, and the colours now look rather dated. It's going to be repainted next year."),
  ("C", "That's a good range. Make sure you compare them, rather than describing each one separately."),
], [mcq([
    ("What surprised the students about research on colour?", ["how much evidence there was", "how weak much of the evidence was", "how expensive colour schemes are"], 1, "'there's much less solid evidence than we expected'."),
    ("Why does Chloe question many of the studies?", ["They were done in laboratories.", "They only studied children.", "They were funded by paint companies."], 0, "'they were done in laboratories rather than real hospitals'."),
    ("According to better studies, what helps older patients most?", ["blue walls", "strong contrast", "bright lighting"], 1, "'contrast matters more than particular colours'."),
    ("What do the students plan for the children's ward?", ["a single colour throughout", "different colour themes for different areas", "white walls with artwork"], 1, "'give each area a different colour theme'."),
    ("What happened at the hospital in Sweden?", ["Children chose the artwork.", "The ward was painted yellow.", "Parents designed the rooms."], 0, "'involve children in choosing the artwork ... in Sweden'."),
  ]),
  match("Comments", [("A", "was chosen by people who use the hospital"), ("B", "is soon going to be changed"), ("C", "was found tiring by some staff"),
                     ("D", "uses natural materials rather than colour"), ("E", "may have helped patients recover faster"), ("F", "was the cheapest to build")], [
    ("Copenhagen", "C", "'some found it tiring after long shifts'."),
    ("Melbourne", "D", "'mostly natural materials, wood and stone'."),
    ("Leeds", "A", "'chosen by a panel of patients'."),
    ("Singapore", "E", "'how long patients stayed, which was shorter than average'."),
    ("Toronto", "B", "'It's going to be repainted next year.'"),
  ], "What do the students say about each hospital? Choose FIVE answers from the box and write the correct letter, A–F."),
])

P4 = part(4, "Buildings that survive earthquakes", "You will hear part of a lecture on engineering about designing buildings to resist earthquakes.",
  {"A": "bf_emma"}, {"A": "Lecturer"}, [
  ("A", "There's a saying among engineers: earthquakes don't kill people, buildings do. Most deaths in earthquakes are caused not by the shaking itself but by the collapse of structures. So today I want to look at how engineers design buildings to survive strong earthquakes."),
  ("A", "When an earthquake occurs, the ground moves rapidly, mainly from side to side. Because a building has mass, it resists this movement, and so the lower part moves with the ground while the upper part lags behind. This creates strong horizontal forces, which most buildings, designed to carry vertical loads, are not built to handle."),
  ("A", "The first principle of earthquake engineering is that a building should be ductile, that is, able to bend and deform without breaking suddenly. Steel is a ductile material, whereas unreinforced brick and stone are brittle and tend to crack and collapse. That's why concrete buildings in earthquake zones are reinforced with steel bars, which hold the concrete together even when it cracks."),
  ("A", "The second principle is regularity. Buildings with simple, symmetrical shapes perform better than those with irregular shapes, such as an L-shape, because the forces are distributed evenly. One particularly dangerous design is the so-called 'soft storey', where the ground floor has large open spaces, for example for shops or parking, and fewer walls than the floors above. In many earthquakes, buildings of this type have collapsed at ground level."),
  ("A", "Engineers have also developed technologies that reduce the force reaching the building. One of the most effective is base isolation. The building sits on flexible bearings, usually made of layers of rubber and steel, which allow the ground to move beneath it while the building itself moves much less. Many hospitals in Japan and California use this system, because they need to keep working after an earthquake."),
  ("A", "Tall buildings may also have dampers, devices that absorb energy. A well-known example is the Taipei one-oh-one tower in Taiwan, which contains a huge steel ball weighing over six hundred tonnes, suspended near the top of the building. When the building sways, the ball moves in the opposite direction, reducing the movement. It has become a tourist attraction in its own right."),
  ("A", "Of course, these technologies are expensive, and the biggest challenge is not designing new buildings but improving existing ones, particularly in poorer countries. Simple, low-cost methods can make a big difference. In Nepal, for example, engineers have trained local builders to add horizontal wooden or concrete bands to traditional stone houses, which helps hold the walls together. Ultimately, the most important factor is often whether building codes, the official rules for construction, are actually enforced."),
], [form("Earthquake-resistant buildings", [
  ("Most earthquake deaths are caused by the collapse of ______.", ["buildings", "structures"], "'caused not by the shaking itself but by the collapse of structures'."),
  ("During an earthquake, the ground moves mainly from side to ______.", ["side"], "'mainly from side to side'."),
  ("A ______ building can bend without breaking suddenly.", ["ductile"], "'a building should be ductile'."),
  ("Concrete is reinforced with steel ______.", ["bars"], "'reinforced with steel bars'."),
  ("Simple, ______ shapes perform better.", ["symmetrical"], "'simple, symmetrical shapes'."),
  ("A 'soft storey' has fewer ______ on the ground floor.", ["walls"], "'fewer walls than the floors above'."),
  ("Base isolation uses bearings made of rubber and ______.", ["steel"], "'layers of rubber and steel'."),
  ("Base isolation is used in many ______ that must keep working.", ["hospitals"], "'Many hospitals in Japan and California use this system'."),
  ("Taipei 101 contains a large steel ______.", ["ball"], "'a huge steel ball'."),
  ("In Nepal, builders add horizontal ______ to stone houses.", ["bands"], "'horizontal wooden or concrete bands'."),
], kind="notes", words="ONE WORD ONLY")])

LISTENING = dict(title="A Celebration Cake, a Food Festival, Hospital Colours and Earthquakes", parts=[P1, P2, P3, P4])

R1 = passage("The Penny Black", [
  ("A", "On 6 May 1840, the world's first adhesive postage stamp, the Penny Black, came into use in Britain. It was a small black rectangle showing the profile of the young Queen Victoria, and it cost one penny. It may seem an insignificant object, but it was part of a reform that transformed communication, first in Britain and then around the world. Within a few decades, almost every country had adopted a similar system, and collecting stamps had become one of the most popular hobbies in the world."),
  ("B", "Before 1840, the British postal system was expensive and complicated. The cost of sending a letter depended on the distance it travelled and the number of sheets of paper it contained, and it was usually paid by the person who received the letter, not the person who sent it. A single-sheet letter from London to Edinburgh could cost more than a shilling, a significant part of a worker's daily wage. Many people found ways to avoid paying, for example by writing coded marks on the outside of the letter, which the recipient could read before refusing to accept it. Members of Parliament, on the other hand, could send letters free of charge, a privilege that was widely abused and that added to the Post Office's costs."),
  ("C", "The reform was largely the work of Rowland Hill, a former schoolteacher with an interest in social reform. In a pamphlet published in 1837, Hill argued that the actual cost of transporting a letter was tiny compared with the cost of administration: calculating charges, collecting money and keeping records. He proposed a single low rate of one penny for any letter weighing up to half an ounce, regardless of distance, to be paid in advance by the sender. Prepayment would be shown by a small printed label, which Hill described as 'a bit of paper just large enough to bear the stamp, and covered at the back with a glutinous wash'."),
  ("D", "Hill's proposals met strong opposition from officials at the Post Office, who predicted that lower prices would cause a disastrous loss of income. However, they were supported by merchants, campaigners and much of the public, and Parliament approved them in 1839. For a short period before the stamps were ready, a temporary rate of fourpence was introduced, followed by the penny rate in January 1840. A competition was held to design the stamp, attracting thousands of entries, but none were judged suitable, and the final design was produced by printers working from an engraving of the queen based on a medal."),
  ("E", "The results were dramatic. In the year before the reform, around 76 million letters were sent in Britain. Within ten years, the number had more than quadrupled. The cheap post made it possible for ordinary people to keep in touch with distant relatives, for businesses to communicate with customers and for campaigners to spread their ideas. Some historians argue that it also encouraged literacy, since there was now a practical reason for people to learn to read and write. The volume of mail also created new jobs and encouraged the building of post offices and pillar boxes, which became familiar features of towns and villages."),
  ("F", "The Penny Black itself was used for only about a year. Because it was black, the red ink used to cancel it, to stop people reusing the stamp, was difficult to see and easy to remove. In 1841, it was replaced by the Penny Red, which was cancelled with black ink. Nevertheless, around 68 million Penny Blacks were printed, and many survive today; while they are prized by collectors, they are not especially rare."),
  ("G", "Other countries soon followed Britain's example. Switzerland and Brazil issued stamps in 1843, and the United States in 1847. In 1874, the General Postal Union, later renamed the Universal Postal Union, was founded to coordinate international mail, establishing the principle that each country would deliver mail from other members without charge. Uniquely, British stamps still carry no country name, only a portrait of the monarch, a reminder that Britain was the first country to use them."),
], [
  tfng([
    ("The Penny Black showed a picture of Queen Victoria.", "TRUE", "Paragraph A."),
    ("Before 1840, the sender usually paid for a letter.", "FALSE", "Paragraph B: usually paid by the person who received it."),
    ("Rowland Hill had worked in the Post Office before 1837.", "FALSE", "Paragraph C: he was a former schoolteacher."),
    ("Post Office officials supported Hill's ideas from the start.", "FALSE", "Paragraph D: strong opposition."),
    ("The winner of the design competition was a famous artist.", "FALSE", "Paragraph D: none were judged suitable."),
    ("The Penny Black is now one of the rarest stamps in the world.", "FALSE", "Paragraph F: 'not especially rare'."),
  ]),
  complete([
    ("Before the reform, cost depended on distance and the number of ______.", ["sheets"], "Paragraph B."),
    ("Hill argued that the main cost of post was ______.", ["administration"], "Paragraph C."),
    ("The penny rate applied to letters up to half an ______.", ["ounce"], "Paragraph C."),
    ("The stamp design was based on a ______.", ["medal"], "Paragraph D."),
    ("Within ten years, letters sent had more than ______.", ["quadrupled"], "Paragraph E."),
    ("The Penny Red was cancelled with ______ ink.", ["black"], "Paragraph F."),
    ("British stamps show no country ______.", ["name"], "Paragraph G."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("The Science of Laughter", [
  ("A", "Laughter is a universal human behaviour. People in every culture laugh, and babies begin to laugh at around three or four months of age, long before they can speak. Yet despite its familiarity, laughter has received surprisingly little scientific attention until recent decades. Researchers are now discovering that it is far more than a response to jokes; it plays a central role in social life, and it may have a long evolutionary history. Studies of brain activity have also begun to reveal which areas are involved in producing and recognising laughter, and how these differ from those involved in speech."),
  ("B", "One of the most surprising findings is how rarely laughter has anything to do with humour. The neuroscientist Robert Provine spent years observing people laughing in natural settings, such as shopping centres and university campuses. He found that only about a fifth of laughter followed anything that could be considered a joke. Most laughter followed ordinary remarks, such as 'I'll see you later' or 'I know what you mean'. Provine also found that speakers laughed more than their listeners, and that people were around thirty times more likely to laugh when they were with others than when they were alone. Even when people were alone, they tended to laugh while watching television or talking on the phone, suggesting that some form of social contact was still involved."),
  ("C", "These observations suggest that laughter is primarily a social signal. It shows friendliness, reduces tension and helps to build relationships. Research by the psychologist Sophie Scott has shown that people are very good at distinguishing between genuine, spontaneous laughter and deliberate, polite laughter, even when they hear only a short recording. Genuine laughter tends to be longer, higher in pitch and more irregular. Interestingly, people laugh more with friends and close relatives than with strangers, and couples who laugh together tend to report greater satisfaction with their relationships."),
  ("D", "Laughter is not unique to humans. Chimpanzees, gorillas and orangutans make panting sounds during play, especially when they are tickled, and researchers believe these sounds share a common origin with human laughter. The difference is that apes make a sound on both the in-breath and the out-breath, whereas human laughter is produced almost entirely on the out-breath, which allows us to produce the familiar 'ha-ha-ha'. Rats also produce high-pitched sounds when tickled by humans, sounds too high for us to hear without special equipment, and they will seek out the hand that tickles them. Such findings suggest that the roots of laughter may go back tens of millions of years, long before the appearance of language."),
  ("E", "Why might laughter have evolved? One theory, proposed by the psychologist Robin Dunbar, is that it helps to maintain bonds in large groups. Monkeys and apes bond through grooming, cleaning each other's fur, but grooming takes a lot of time and can only be done with one partner at a time. Laughter, by contrast, can involve several people at once. Dunbar found that laughing together releases endorphins, chemicals in the brain that produce feelings of pleasure and reduce pain. In one experiment, people who had watched a comedy video were able to tolerate more pain than those who had watched a documentary."),
  ("F", "Claims about the health benefits of laughter should be treated with caution. Laughter can temporarily increase heart rate and breathing, and some studies suggest it may reduce stress hormones, but the evidence that it improves long-term health is limited. 'Laughter yoga', in which groups laugh deliberately without jokes, has become popular in many countries, and participants often report feeling better, but it is difficult to separate the effect of laughter from that of exercise, social contact and positive expectations."),
  ("G", "What is clear is that laughter is contagious. Simply hearing someone laugh activates areas of the brain involved in preparing facial movements, which may explain why we often find ourselves laughing when others do, even without knowing why. Television producers have long exploited this effect by adding recorded laughter to comedy programmes, and studies show that it does make audiences laugh more, even though many viewers say they find it irritating."),
], [
  headings(["A common behaviour with little research", "Laughter usually has nothing to do with jokes", "A signal for social relationships",
            "Our animal relatives", "A way of bonding with many people", "Uncertain health benefits", "The history of comedy", "Why laughter spreads"], [
    ("B", "ii", "Paragraph B: only a fifth followed a joke."),
    ("C", "iii", "Paragraph C: social signal."),
    ("D", "iv", "Paragraph D: apes and rats."),
    ("E", "v", "Paragraph E: Dunbar and large groups."),
    ("F", "vi", "Paragraph F: caution about health claims."),
    ("G", "viii", "Paragraph G: contagious laughter."),
  ]),
  features("List of Researchers", [("A", "Robert Provine"), ("B", "Sophie Scott"), ("C", "Robin Dunbar")], [
    ("People can tell real laughter from polite laughter.", "B", "Paragraph C."),
    ("Laughing together may increase tolerance of pain.", "C", "Paragraph E."),
    ("Speakers laugh more than the people listening to them.", "A", "Paragraph B."),
  ], "Match each finding with the correct researcher, A, B or C."),
  rmcq([
    ("How does human laughter differ from that of apes?", ["It is quieter.", "It is produced mainly when breathing out.", "It only happens during play.", "It starts later in life."], 1, "Paragraph D."),
    ("Why does the writer say laughter yoga results are hard to interpret?", ["Few people take part.", "Other factors may explain the benefits.", "It is only practised in one country.", "Participants do not enjoy it."], 1, "Paragraph F."),
    ("What does the writer say about recorded laughter on television?", ["It has no effect on audiences.", "It increases laughter despite annoying some viewers.", "It has been banned.", "It is only used in children's programmes."], 1, "Paragraph G."),
    ("At what age do babies usually begin to laugh?", ["one month", "three or four months", "one year", "when they start to speak"], 1, "Paragraph A."),
  ]),
])

R3 = passage("Can We Trust Our Memories?", [
  ("A", "Most of us think of memory as a kind of recording: an accurate, if incomplete, record of what happened, stored in the brain and replayed when we remember. Decades of research have shown that this view is wrong. Memory is not a recording but a reconstruction. Each time we recall an event, we rebuild it from fragments, filling in gaps with knowledge, expectations and information we have encountered since. The psychologist Frederic Bartlett first demonstrated this in the 1930s, when he asked people to retell an unfamiliar folk story and found that, with each retelling, they changed details to fit their own cultural expectations. As a result, our memories can change over time, sometimes dramatically, without our being aware of it."),
  ("B", "Some of the most influential research in this area was carried out by the American psychologist Elizabeth Loftus. In a famous experiment in 1974, participants watched a film of a car accident and were then asked how fast the cars were going when they 'hit', 'smashed into' or 'contacted' each other. Those who heard the word 'smashed' gave higher estimates of speed. A week later, they were also more likely to report having seen broken glass, even though there had been none in the film. A single word in a question had altered their memory of the event."),
  ("C", "Loftus went further, showing that entirely false memories could be created. In the 'lost in the mall' study, participants were given short descriptions of events from their childhood, supposedly provided by family members. Three were true, but one, about being lost in a shopping centre as a young child, was invented. After being interviewed several times, around a quarter of participants came to remember the false event, sometimes in considerable detail. Later studies using doctored photographs, such as images showing participants on a hot-air balloon ride they had never taken, produced similar results."),
  ("D", "These findings have important consequences for the legal system. Eyewitness testimony is often highly persuasive to juries, yet it can be unreliable. In the United States, mistaken eyewitness identification has been a factor in around seventy per cent of convictions later overturned by DNA evidence. Research has shown that the way police conduct identity parades and interviews can strongly influence what witnesses remember. As a result, many police forces have changed their procedures, for example by ensuring that the officer conducting an identity parade does not know which person is the suspect, so that they cannot give unconscious hints. Witnesses are also now often asked how confident they are immediately after making an identification, before their confidence can be increased by later feedback."),
  ("E", "Confidence is not a reliable guide either. People often feel very certain about memories of dramatic public events, known as 'flashbulb memories'. After the attacks of 11 September 2001, researchers asked people to describe where they were when they heard the news, and then asked them again months and years later. Although participants remained highly confident, their accounts changed considerably over time, and many of the details were inconsistent with what they had originally reported."),
  ("F", "Why would the brain work in such an apparently unreliable way? Many psychologists argue that reconstruction is not a flaw but a feature. A memory system that stored every detail exactly would be inefficient and inflexible. By storing the gist of experiences and combining them with general knowledge, the brain can use the past to make predictions about the future and adapt to new situations. The price of this flexibility is occasional error. Some researchers point out that the same processes that allow us to imagine future events, such as planning a holiday, are also involved in remembering the past."),
  ("G", "None of this means that memory is generally untrustworthy. In everyday life, most of our memories are accurate enough for our purposes. The research does, however, suggest that we should be humble about our recollections, particularly when they concern events long ago, or when they have been discussed and retold many times. As Loftus has put it, memory, like liberty, is a fragile thing."),
], [
  tfng([
    ("Memory works like an accurate recording of events.", "NO", "Paragraph A: 'this view is wrong'."),
    ("In Loftus's 1974 study, the word used in a question affected memories.", "YES", "Paragraph B."),
    ("Most participants in the 'lost in the mall' study remembered the false event.", "NO", "Paragraph C: around a quarter."),
    ("Changes to police procedures have eliminated mistaken identifications.", "NOT GIVEN", "Paragraph D describes changes, not their results."),
    ("Strong confidence in a memory guarantees that it is correct.", "NO", "Paragraph E."),
  ], yn=True),
  rmcq([
    ("In the car accident study, participants who heard 'smashed' were more likely to", ["forget the film", "report seeing broken glass", "estimate lower speeds", "refuse to answer"], 1, "Paragraph B."),
    ("What role has mistaken eyewitness identification played in the US?", ["It caused most crimes.", "It contributed to many wrongful convictions.", "It has rarely been a problem.", "It led to the use of photographs."], 1, "Paragraph D."),
    ("What happened to people's memories of 11 September 2001?", ["They stayed exactly the same.", "They changed but confidence stayed high.", "They became less confident.", "They disappeared completely."], 1, "Paragraph E."),
    ("According to paragraph F, reconstruction allows the brain to", ["store every detail", "make predictions about the future", "avoid all errors", "remember faster"], 1, "Paragraph F."),
  ]),
  complete([
    ("Loftus used doctored ______ showing a balloon ride.", ["photographs", "photos"], "Paragraph C."),
    ("The officer at an identity parade should not know who the ______ is.", ["suspect"], "Paragraph D."),
    ("Vivid memories of dramatic public events are called ______ memories.", ["flashbulb"], "Paragraph E."),
    ("The brain stores the ______ of experiences.", ["gist"], "Paragraph F."),
    ("Loftus compared memory to ______.", ["liberty"], "Paragraph G."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="The Penny Black · The Science of Laughter · Can We Trust Our Memories?", passages=[R1, R2, R3])

WRITING = dict(title="The Life Cycle of a Salmon and Protecting the Environment",
  t1={"prompt": "The diagram below shows the life cycle of a species of salmon.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "process", "title": "The life cycle of the salmon", "cycle": True, "steps": [
        "Eggs laid among stones in an upper river", "Young fish (fry) hatch and stay in the river for 1–2 years", "Smolts swim downstream to the sea",
        "Adults grow in the ocean for 1–4 years", "Adults return upstream to their home river", "Adults lay eggs and most die"]}},
  t2={"prompt": "Some people believe that protecting the environment is the responsibility of governments and large companies. Others think that individuals should also play an important role.\n\nDiscuss both these views and give your own opinion.\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Home and Accommodation",
  p1={"topic": "where you live", "qs": ["Do you live in a house or a flat?", "What's your favourite room in your home? Why?",
       "Who do you live with?", "Would you like to move somewhere else in the future?"]},
  p2={"card": "Describe a house or flat you would like to live in.",
      "bullets": ["where it would be", "what it would look like", "who you would live there with"], "explain": "and explain why you would like to live there."},
  p3={"topic": "housing", "qs": ["Why is housing so expensive in many cities?", "Is it better to rent or to buy a home?",
       "How have homes changed compared with the past?", "Should governments provide housing for people on low incomes?"]})

MOCK = mock(10, LISTENING, READING, WRITING, SPEAKING)
