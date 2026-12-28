from kit import *

P1 = part(1, "Renting a flat", "You will hear a student calling a letting agency about flats to rent.",
  {"A": "bf_emma", "B": "am_michael"}, {"A": "Agent", "B": "Student"}, [
  ("A", "Good morning, City Lets. This is Rachel."),
  ("B", "Hi, I'm starting a master's course in October and I'm looking for a flat near the university."),
  ("A", "Okay. We've got a few available at the moment. Are you looking to share, or live on your own?"),
  ("B", "On my own, ideally. My budget is about seven hundred pounds a month."),
  ("A", "Right. I've got three that might suit you. The first is on Ferndale Avenue. It's a one-bedroom flat on the ground floor, and the rent is six hundred and fifty pounds a month."),
  ("B", "That sounds good. Is it furnished?"),
  ("A", "Yes, fully furnished. The only thing is that it doesn't have a garden, but there's a large park opposite. And bills aren't included, so you'd pay for gas and electricity on top."),
  ("B", "I see. What about the second one?"),
  ("A", "That's on Quayside, right by the river. It's a studio flat, so the bedroom and living area are one room, but it's very modern, on the fourth floor, with a balcony. It's six hundred and ninety, and that includes all bills."),
  ("B", "That's interesting. How far is it from the university?"),
  ("A", "About twenty-five minutes on foot, or ten by bus."),
  ("B", "And the third?"),
  ("A", "The third is on Hillside Road. It's a bit bigger, a one-bedroom flat with a separate kitchen, for seven hundred and twenty pounds. The advantage is that it's only a five-minute walk to the main campus. The disadvantage is that it's above a restaurant, so it can be noisy in the evenings."),
  ("B", "Hmm. I think I'd like to see the Quayside one first, and maybe Ferndale Avenue."),
  ("A", "Sure. Can I take some details? Your name?"),
  ("B", "Lucas Brennan. B, R, E, N, N, A, N."),
  ("A", "And when could you view them?"),
  ("B", "I'm free on Friday afternoon."),
  ("A", "Friday at two o'clock? I could show you both in one visit."),
  ("B", "Perfect. Is there anything I need to bring?"),
  ("A", "If you decide to take one, we'll need a reference from a previous landlord, or if you've been living with your parents, a letter from your university will do. And we ask for a deposit equal to five weeks' rent."),
  ("B", "Okay. What's the minimum contract length?"),
  ("A", "Most of our flats are let for twelve months, but the Quayside landlord will accept nine, which might suit a student better."),
  ("B", "That's very helpful. See you on Friday."),
], [form("Flats available", [
  ("Ferndale Avenue: one-bedroom, ______ floor", ["ground"], "'on the ground floor'."),
  ("Ferndale Avenue: rent £______ per month", ["650", "six hundred and fifty"], "'six hundred and fifty pounds a month'."),
  ("Ferndale Avenue: no garden, but a ______ opposite", ["park"], "'there's a large park opposite'."),
  ("Quayside: a ______ flat with a balcony", ["studio"], "'It's a studio flat'."),
  ("Quayside: rent includes all ______", ["bills"], "'that includes all bills'."),
  ("Quayside: ten minutes to university by ______", ["bus"], "'or ten by bus'."),
  ("Hillside Road: problem — above a ______", ["restaurant"], "'it's above a restaurant'."),
  ("Viewing: Friday at ______", ["2", "two", "2 o'clock", "2pm"], "'Friday at two o'clock?'"),
  ("Need: reference or a ______ from the university", ["letter"], "'a letter from your university will do'."),
  ("Quayside minimum contract: ______ months", ["9", "nine"], "'the Quayside landlord will accept nine'."),
], kind="table")])

P2 = part(2, "The new Riverside Leisure Centre", "You will hear a local radio presenter talking about a new leisure centre.",
  {"A": "bm_lewis"}, {"A": "Presenter"}, [
  ("A", "And now some local news. After almost three years of building work, the new Riverside Leisure Centre opens to the public next Saturday. I was lucky enough to be given a tour this week, so let me tell you what to expect."),
  ("A", "The centre has four floors. On the ground floor, as you'd expect, is the swimming pool. It's twenty-five metres long, and there's a separate learner pool for young children. One unusual feature is that the main pool has a moving floor, which means its depth can be changed for different activities."),
  ("A", "The first floor is where you'll find the gym. It's twice the size of the gym at the old centre and has a dedicated area for older people, with equipment that's easier on the joints. There's also a small café on this floor, overlooking the pool."),
  ("A", "On the second floor are two dance studios, which will be used for classes such as yoga and pilates, and a climbing wall, which goes up through two floors. The climbing wall is suitable for complete beginners, but children under twelve must be with an adult."),
  ("A", "Finally, the top floor has the sports hall, for basketball, badminton and so on, and a meeting room which local groups can book free of charge."),
  ("A", "So what about prices? Well, the council has decided to keep things simple. There's a single monthly membership, which covers everything. Students and people over sixty-five get a thirty per cent discount. You can also pay for individual visits, although that works out more expensive if you go more than twice a week."),
  ("A", "Parking was a big issue at the old centre, and I'm pleased to say the new one has a much bigger car park. But the council is encouraging people to come by bike, and there are secure bike racks right outside the main door."),
  ("A", "On the opening day itself, everything will be free, and there'll be taster sessions all day. The official opening is at ten o'clock and will be performed by the Olympic swimmer Grace Adebayo, who learned to swim at the old pool when she was a child."),
], [match("Floors", [("A", "ground floor"), ("B", "first floor"), ("C", "second floor"), ("D", "top floor")], [
    ("learner pool", "A", "'On the ground floor ... a separate learner pool'."),
    ("café", "B", "'a small café on this floor' — the first floor."),
    ("yoga classes", "C", "Dance studios on the second floor for yoga and pilates."),
    ("climbing wall", "C", "'On the second floor ... a climbing wall'."),
    ("free meeting room", "D", "'the top floor has ... a meeting room which local groups can book free'."),
  ], "Which floor is each facility on? Write the correct letter, A–D. You may use any letter more than once."),
  mcq([
    ("What is unusual about the main pool?", ["It is longer than normal pools.", "Its depth can be adjusted.", "It is heated by solar power."], 1, "'its depth can be changed for different activities'."),
    ("The gym includes a special area for", ["children", "older people", "professional athletes"], 1, "'a dedicated area for older people'."),
    ("Children under twelve can use the climbing wall if they", ["have done a course", "are with an adult", "come at weekends"], 1, "'children under twelve must be with an adult'."),
    ("Who gets a discount on membership?", ["families", "students and people over 65", "people who live nearby"], 1, "'Students and people over sixty-five get a thirty per cent discount'."),
    ("Grace Adebayo is connected to the centre because she", ["designed the new pool", "learned to swim at the old pool", "works as a coach there"], 1, "'who learned to swim at the old pool when she was a child'."),
  ]),
])

P3 = part(3, "A psychology experiment", "You will hear two psychology students, Mia and Ben, discussing an experiment they carried out.",
  {"A": "bf_isabella", "B": "am_adam"}, {"A": "Mia", "B": "Ben"}, [
  ("A", "So, Ben, we need to write up the experiment on background noise and concentration. Shall we start with what we were expecting?"),
  ("B", "Sure. Our hypothesis was that people would do worse on the reading task when there was music playing, and worst of all with music that had lyrics."),
  ("A", "And that's mostly what happened. The silent group got the highest scores, and the group with lyrics got the lowest."),
  ("B", "But the instrumental music group did almost as well as the silent group. I didn't expect that."),
  ("A", "No. Although we only had fifteen people in each group, so we can't say much about such a small difference."),
  ("B", "True. We should mention sample size as a limitation. What else went wrong?"),
  ("A", "Well, some participants told us they already knew the text we used. It was from a well-known novel."),
  ("B", "Oh yes. That could have helped them answer the questions without really reading carefully. Next time we should write our own text."),
  ("A", "Agreed. And another thing: we tested people at different times of day. The morning groups might have been more alert."),
  ("B", "Good point. Okay, now we need to compare our results with previous studies. I've made notes on five of them."),
  ("A", "Go on."),
  ("B", "The Salame and Baddeley study from the eighties found that speech in the background was more distracting than music without words. So that supports our findings."),
  ("A", "And the Furnham study?"),
  ("B", "That's the one about personality. They found that introverts were more affected by music than extroverts. We didn't measure personality, so we can't compare directly, but we could suggest it for future research."),
  ("A", "What about the study with the coffee shop noise?"),
  ("B", "Mehta's study. They found that a moderate level of noise actually improved creative thinking. But that was a different kind of task, so it doesn't really contradict us."),
  ("A", "Then there's Perham's study. Didn't they find the opposite of us?"),
  ("B", "Not exactly. They found that even music people liked reduced their performance. That's consistent with our lyrics group."),
  ("A", "And the last one, the school study by Hallam?"),
  ("B", "That found that calming music improved children's behaviour in class, but they didn't measure reading at all. So it's not very relevant, to be honest."),
], [mcq([
    ("What was the students' hypothesis?", ["Music would improve reading.", "Music with lyrics would be most distracting.", "Instrumental music would be most distracting."], 1, "'worst of all with music that had lyrics'."),
    ("What surprised Ben?", ["how well the instrumental group did", "how badly the silent group did", "how many people took part"], 0, "'the instrumental music group did almost as well as the silent group'."),
    ("Why can't they draw firm conclusions from the small difference?", ["The groups were too small.", "The test was too easy.", "The music was too quiet."], 0, "'we only had fifteen people in each group'."),
    ("What problem was there with the reading text?", ["It was too long.", "Some people had read it before.", "It contained difficult words."], 1, "'some participants told us they already knew the text'."),
    ("What do they decide to do next time?", ["test everyone in the morning", "write their own text", "use more groups"], 1, "'Next time we should write our own text.'"),
  ]),
  match("Comments", [("A", "supports their findings"), ("B", "suggests an idea for further research"), ("C", "involved a different type of task"),
                     ("D", "has been criticised by other researchers"), ("E", "is not closely related to their experiment")], [
    ("Salame and Baddeley", "A", "'So that supports our findings.'"),
    ("Furnham", "B", "'we could suggest it for future research'."),
    ("Mehta", "C", "'that was a different kind of task'."),
    ("Perham", "A", "'That's consistent with our lyrics group.'"),
    ("Hallam", "E", "'they didn't measure reading at all. So it's not very relevant'."),
  ], "What do the students say about each study? Write the correct letter, A–E. You may use any letter more than once."),
])

P4 = part(4, "How desert plants survive", "You will hear part of a lecture in a botany course about plants that live in deserts.",
  {"A": "bm_george"}, {"A": "Lecturer"}, [
  ("A", "Today we're looking at one of the harshest environments for plant life: the desert. Deserts are usually defined as places that receive less than two hundred and fifty millimetres of rain a year, and many receive far less. Yet thousands of plant species live in them. How do they manage it?"),
  ("A", "Broadly, desert plants follow one of three strategies. The first is to avoid the dry season altogether. These are the so-called ephemerals. Their seeds lie in the soil, sometimes for years, until rain arrives. Then they germinate, grow, flower and produce new seeds in just a few weeks. Interestingly, many seeds contain chemicals that stop them germinating after only a light shower. They need a heavy fall of rain, which ensures there'll be enough moisture to complete their life cycle."),
  ("A", "The second strategy is to store water. The best-known examples are cacti, which keep water in their thick stems. A large saguaro cactus can hold several tonnes of water after rain. The stems often have folds, rather like the folds of an accordion, which allow them to expand when they absorb water and shrink as it is used. Most cacti have no leaves at all; their spines are actually modified leaves, which lose very little water and also protect the plant from animals."),
  ("A", "Cacti also have a special way of carrying out photosynthesis. Most plants open the tiny pores in their leaves, called stomata, during the day to take in carbon dioxide. But in the desert, this would mean losing a lot of water through evaporation. So cacti open their stomata at night, when it's cooler, store the carbon dioxide as an acid, and then use it for photosynthesis during the day with the pores closed."),
  ("A", "The third strategy is to find water that other plants can't reach. Some desert shrubs have extremely deep roots. The mesquite tree, for example, has roots that have been found more than fifty metres below the surface. Other plants take the opposite approach, with a wide network of shallow roots just below the surface, which can absorb water quickly from brief showers before it evaporates."),
  ("A", "Desert plants also reduce water loss in other ways. Many have small leaves, or leaves covered in fine hairs, which reflect sunlight and trap a layer of moist air close to the surface. Some, like the creosote bush, have a waxy coating on their leaves. And some drop their leaves entirely during the driest months."),
  ("A", "Finally, it's worth mentioning that desert plants are increasingly valuable to humans. As the climate changes and water becomes scarcer, scientists are studying them to develop crops that need less water."),
], [form("Desert plants", [
  ("Deserts: less than 250 ______ of rain a year", ["millimetres", "mm", "millimeters"], "'less than two hundred and fifty millimetres of rain a year'."),
  ("Ephemeral seeds contain ______ that stop them growing after light rain.", ["chemicals"], "'many seeds contain chemicals that stop them germinating'."),
  ("Cacti store water in their ______.", ["stems"], "'keep water in their thick stems'."),
  ("Folds allow the stems to ______ when they take in water.", ["expand"], "'allow them to expand when they absorb water'."),
  ("Spines protect cacti from ______.", ["animals"], "'also protect the plant from animals'."),
  ("Cacti open their stomata at ______.", ["night"], "'cacti open their stomata at night'."),
  ("Carbon dioxide is stored as an ______.", ["acid"], "'store the carbon dioxide as an acid'."),
  ("Mesquite roots have been found over ______ metres deep.", ["50", "fifty"], "'more than fifty metres below the surface'."),
  ("Fine ______ on leaves reflect sunlight.", ["hairs"], "'leaves covered in fine hairs, which reflect sunlight'."),
  ("The creosote bush has a ______ coating on its leaves.", ["waxy"], "'a waxy coating on their leaves'."),
], kind="notes", words="ONE WORD AND/OR A NUMBER")])

LISTENING = dict(title="Renting a Flat, a Leisure Centre, Noise and Concentration, Desert Plants", parts=[P1, P2, P3, P4])

R1 = passage("The Humble Pencil", [
  ("A", "Few objects are as ordinary as the pencil, yet its history involves geology, chemistry, war and international trade. The story begins in the 1560s, when a large deposit of an unusual black mineral was discovered in Borrowdale, in the north of England. Local farmers found that it left a dark mark and used it to label their sheep. The mineral was graphite, although at the time it was thought to be a kind of lead, which is why we still speak of pencil 'lead' today, even though pencils have never contained the metal. Before graphite was known, people had written with sticks of real lead, which leaves a faint grey line, and the name was simply transferred to the new material."),
  ("B", "The Borrowdale graphite was exceptionally pure and solid, which meant it could be sawn into thin sticks. To keep the users' hands clean, the sticks were at first wrapped in string or sheepskin, and later inserted into hollowed-out pieces of wood. Graphite also proved valuable for another reason: it could be used to line the moulds in which cannonballs were made, producing smoother, rounder shot. As a result, the English government took control of the mine, which was flooded when not in use to prevent theft, and armed guards were placed at its entrance. Workers leaving the mine were searched, and stealing graphite became a crime punishable by imprisonment, a measure of how valuable the mineral had become."),
  ("C", "Other countries had to make do with inferior graphite, which was too powdery to be cut into sticks. In Germany, manufacturers mixed graphite powder with sulphur and other substances, but the results were brittle and of poor quality. The real breakthrough came in France in 1795. Because of war with England, France was cut off from Borrowdale graphite, and the government asked an engineer named Nicolas-Jacques Conté to find an alternative. Conté discovered that powdered graphite mixed with clay could be shaped into rods and baked in a kiln. By changing the proportion of clay, he could make pencils that were harder or softer, lighter or darker. The same method allowed manufacturers to use graphite of much lower quality, since impurities could be removed during the mixing process, and it freed France from dependence on English supplies."),
  ("D", "Conté's method is essentially the one still used today. The familiar grading system, from very hard H pencils to very soft B pencils, reflects the amount of clay in the mixture: more clay gives a harder, paler line, while more graphite gives a softer, darker one. HB, in the middle of the scale, is the most widely used. The letter F, found on some pencils, stands for 'fine point', since an F pencil can be sharpened to a fine point. In some countries, numbers are used instead of letters, so that a pencil marked '2' in the United States is roughly equivalent to an HB pencil in Europe, a source of confusion for students taking computer-marked exams."),
  ("E", "In the nineteenth century, pencil making became a major industry, particularly in Germany and the United States. In the US, one of the best-known manufacturers was the family business of John Thoreau, father of the writer Henry David Thoreau, who himself worked in the company for several years and developed an improved method of grinding graphite. American manufacturers also began to use cedar wood from Florida, which was soft enough to sharpen easily but did not split. As demand grew, so many cedar trees were cut down that by the early twentieth century manufacturers were buying old fences and farm buildings in order to reuse the wood."),
  ("F", "The yellow colour of many pencils also has a story. In the 1890s, the Austrian company Koh-i-Noor launched a high-quality pencil painted yellow, a colour associated with China, which was believed to produce the finest graphite. The pencil was so successful that other manufacturers copied the colour, and in the United States yellow became the standard for ordinary pencils. Today, around three-quarters of pencils sold in North America are yellow. In other parts of the world, different traditions developed: in Germany, many pencils are green, while in parts of South America, red is the most common colour."),
  ("G", "Despite the arrival of the ballpoint pen and the computer, the pencil has survived remarkably well. Billions are still made every year. Its advantages are simple: it is cheap, it works upside down and in extreme temperatures, and its marks can be erased. Astronauts have used pencils in space, although the graphite dust produced can be a hazard to equipment, and many artists still regard it as the most expressive drawing tool ever invented."),
], [
  tfng([
    ("Farmers in Borrowdale used graphite to mark their animals.", "TRUE", "Paragraph A: 'used it to label their sheep'."),
    ("Pencils used to contain small amounts of lead.", "FALSE", "Paragraph A: 'pencils have never contained the metal'."),
    ("The Borrowdale mine was flooded to stop people stealing graphite.", "TRUE", "Paragraph B: 'flooded when not in use to prevent theft'."),
    ("German pencils were more popular than English ones in the 18th century.", "NOT GIVEN", "Paragraph C says German pencils were poor; popularity is not compared."),
    ("Conté was a chemist working for a private company.", "FALSE", "Paragraph C: he was 'an engineer' asked by 'the government'."),
    ("HB pencils are used more than any other grade.", "TRUE", "Paragraph D: 'HB ... is the most widely used'."),
  ]),
  complete([
    ("Graphite was used in making ______ for the army.", ["cannonballs"], "Paragraph B."),
    ("Conté baked his mixture of graphite and ______ in a kiln.", ["clay"], "Paragraph C."),
    ("The letter F means 'fine ______'.", ["point"], "Paragraph D."),
    ("Henry David Thoreau improved the method of ______ graphite.", ["grinding"], "Paragraph E."),
    ("US makers used ______ wood because it was easy to sharpen.", ["cedar"], "Paragraph E."),
    ("Yellow was linked with ______, thought to have the best graphite.", ["China"], "Paragraph F."),
    ("A problem with pencils in space is graphite ______.", ["dust"], "Paragraph G."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("Saving the World's Coral Reefs", [
  ("A", "Coral reefs cover less than one per cent of the ocean floor, yet they support around a quarter of all marine species. They protect coastlines from storms, provide food for hundreds of millions of people and bring billions of dollars a year in tourism. But they are in serious trouble. Since the 1950s, the world has lost roughly half of its living coral, and scientists warn that most of what remains could disappear this century if ocean temperatures continue to rise. Pollution from farming, overfishing and damage from boat anchors and coastal construction add to the pressure, making it harder for reefs to recover from each new disturbance."),
  ("B", "The main threat is bleaching. Corals are animals, but they depend on tiny algae that live inside their tissues and provide most of their food through photosynthesis. When the water becomes too warm for a prolonged period, the relationship breaks down and the corals expel the algae, losing their colour and turning white. Bleached corals are not dead, and they can recover if temperatures fall quickly, but if the stress continues for several weeks, they starve. Mass bleaching events, once rare, now occur every few years on many reefs. Australia's Great Barrier Reef, the largest reef system in the world, experienced mass bleaching in 2016, 2017, 2020, 2022 and 2024, leaving little time for recovery between events."),
  ("C", "Faced with this crisis, scientists and conservationists have developed a range of techniques to restore damaged reefs. The most widespread is coral gardening. Small fragments are broken from healthy corals and grown in underwater nurseries, often hung on structures that look like trees made of plastic pipe. When they have grown large enough, typically after six to twelve months, they are attached to damaged areas of reef. Because many corals can reproduce by fragmentation, a single parent colony can produce hundreds of new pieces. Volunteers, including tourists, are increasingly involved in this work, cleaning the nurseries and helping to attach fragments, which also raises awareness of the threats that reefs face."),
  ("D", "A more recent approach involves helping corals to reproduce sexually. Many species spawn just once a year, releasing eggs and sperm into the water on a few nights after a full moon. Researchers collect this spawn, raise the larvae in tanks and then release them onto reefs where natural reproduction has failed. This method has the advantage of producing genetically diverse corals, which may be more able to adapt to changing conditions than the clones produced by fragmentation. However, the survival rate of young corals in the wild is very low, and researchers are experimenting with small ceramic devices on which larvae can settle and grow before being wedged into the reef."),
  ("E", "Some scientists are going further, attempting to breed corals that can tolerate higher temperatures. This 'assisted evolution' involves selecting corals that survived previous heatwaves and crossing them, or exposing young corals to gradually increasing temperatures to make them more resistant. Others are experimenting with the algae themselves, looking for strains that remain with their hosts in warmer water. These approaches are promising but controversial, since releasing altered organisms into the wild could have unforeseen consequences."),
  ("F", "Critics point out that even the largest restoration projects cover only a few hectares, while reefs around the world cover hundreds of thousands of square kilometres. The cost is also high: estimates range from tens of thousands to millions of dollars per hectare. Restoration, they argue, can never keep pace with the scale of loss, and there is a risk that it distracts attention and funding from the only long-term solution, which is to reduce the greenhouse gas emissions that are warming the oceans."),
  ("G", "Most reef scientists accept this criticism but argue that restoration still has a role. It can protect reefs that are particularly important for tourism or coastal protection, preserve the genetic diversity of corals until conditions improve, and help communities that depend on reefs to stay involved in their protection. In this view, restoration does not replace action on climate change; rather, it buys time."),
], [
  headings(["A decline that threatens many benefits", "Why rising temperatures harm corals", "Growing new corals from pieces",
            "Using natural spawning", "Creating stronger corals", "Problems of size and cost", "The role of local fishermen", "A temporary but useful measure"], [
    ("A", "i", "Paragraph A: benefits and loss of half the world's coral."),
    ("B", "ii", "Paragraph B: bleaching caused by warm water."),
    ("C", "iii", "Paragraph C: coral gardening using fragments."),
    ("D", "iv", "Paragraph D: collecting spawn."),
    ("E", "v", "Paragraph E: assisted evolution for heat tolerance."),
    ("F", "vi", "Paragraph F: small area and high cost."),
    ("G", "viii", "Paragraph G: 'it buys time'."),
  ]),
  rmcq([
    ("According to paragraph B, bleached corals", ["are already dead", "can recover if water cools quickly", "contain more algae than usual", "only appear in shallow water"], 1, "'they can recover if temperatures fall quickly'."),
    ("Coral fragments are usually moved to the reef after", ["one month", "six to twelve months", "two years", "one full moon"], 1, "Paragraph C."),
    ("What advantage of sexual reproduction is mentioned?", ["It is cheaper.", "It is faster.", "It produces more genetic variety.", "It works in deeper water."], 2, "Paragraph D: 'genetically diverse corals'."),
    ("Why is assisted evolution controversial?", ["It is too expensive.", "Its effects in nature are uncertain.", "It has never worked in laboratories.", "It kills the algae."], 1, "Paragraph E: 'unforeseen consequences'."),
    ("What do critics fear about restoration projects?", ["They could take attention away from reducing emissions.", "They damage healthy reefs.", "They are not supported by local people.", "They encourage too many tourists."], 0, "Paragraph F."),
    ("The writer's overall view of reef restoration is that it", ["should be abandoned", "is the best solution to climate change", "is useful but not a complete answer", "should only be done by governments"], 2, "Paragraph G: 'does not replace action on climate change ... it buys time'."),
  ]),
])

R3 = passage("Can Happiness Be Measured?", [
  ("A", "For most of the twentieth century, governments judged the success of their countries mainly by economic output, measured as gross domestic product, or GDP. Rising GDP was taken to mean that people were better off. But as early as 1968, the American politician Robert Kennedy observed that GDP measures everything except that which makes life worthwhile. In recent decades, a growing number of economists and policymakers have taken this criticism seriously and begun to ask whether it is possible, and useful, to measure happiness directly. The question is not merely academic: what governments choose to measure strongly influences what they try to improve."),
  ("B", "The most common method is simply to ask people. In large surveys, respondents are asked questions such as 'Overall, how satisfied are you with your life nowadays?' and invited to answer on a scale from zero to ten. Sceptics argue that such answers are too subjective to be meaningful, and that they may be influenced by trivial factors such as the weather on the day of the survey. Supporters respond that, while individual answers vary, large samples produce remarkably stable results, and that life satisfaction scores correlate well with other indicators, such as how often people smile, how their friends rate their happiness and even their risk of heart disease."),
  ("C", "One of the best-known findings in this field is the so-called Easterlin paradox, named after the economist Richard Easterlin. In 1974, he reported that, within any given country, richer people tend to be happier than poorer people, but that as countries become richer over time, average happiness does not seem to rise. One explanation is that people compare themselves with others: if everyone's income rises, no one feels better off. Another is adaptation: we quickly get used to higher living standards and start to take them for granted. A frequently quoted study found that, a year after their win, lottery winners were not significantly happier than people who had won nothing, although later research with larger samples has questioned this result."),
  ("D", "The paradox has been challenged. Economists Betsey Stevenson and Justin Wolfers, using larger data sets covering more countries, argued in 2008 that there is in fact a clear relationship between national income and life satisfaction, and that it does not disappear as countries become wealthier. The debate continues, but most researchers now agree that money matters most when people are poor, and that beyond a certain point, other factors become relatively more important."),
  ("E", "What are those factors? Research consistently highlights the importance of social relationships, health, having a job, and a sense of freedom and trust. Unemployment, in particular, has a large and lasting effect: people who lose their jobs report much lower life satisfaction, an effect that cannot be explained by the loss of income alone. Long commutes also appear to reduce well-being, and people seem to underestimate their cost when choosing where to live. By contrast, spending money on experiences, such as holidays or meals with friends, tends to bring more lasting satisfaction than spending it on possessions, possibly because experiences are often shared with other people."),
  ("F", "Some governments have started to use these findings. The kingdom of Bhutan famously adopted 'Gross National Happiness' as a guiding principle in the 1970s. More recently, the United Kingdom began publishing official statistics on well-being, and New Zealand introduced a 'well-being budget' in 2019, requiring government spending to be judged partly by its effect on people's quality of life. The annual World Happiness Report, which ranks countries according to survey data, now attracts wide media attention. Nordic countries such as Finland and Denmark regularly appear at the top of the rankings, a result usually attributed to high levels of trust, good public services and a strong sense of social security."),
  ("G", "Critics warn that governments should be cautious. Happiness, they argue, is a personal matter, and a state that sets out to make its citizens happy may become intrusive. Others worry that well-being measures could be manipulated for political purposes. Even supporters accept that happiness data should complement, rather than replace, traditional economic statistics. Yet the underlying question, what kind of progress really matters, is unlikely to go away."),
], [
  tfng([
    ("Robert Kennedy believed GDP failed to measure what is most important in life.", "YES", "Paragraph A."),
    ("The weather on the day of a survey always changes people's answers significantly.", "NO", "Paragraph B: large samples produce 'remarkably stable results'."),
    ("Life satisfaction scores are linked to physical health risks.", "YES", "Paragraph B: 'even their risk of heart disease'."),
    ("Most researchers now believe money has no effect on happiness.", "NO", "Paragraph D: money matters most when people are poor."),
  ], yn=True),
  features("List of People", [("A", "Richard Easterlin"), ("B", "Betsey Stevenson and Justin Wolfers"), ("C", "Robert Kennedy")], [
    ("found that national happiness did not increase as countries grew richer", "A", "Paragraph C."),
    ("used more data to show a link between national income and satisfaction", "B", "Paragraph D."),
    ("made an early criticism of economic measures of success", "C", "Paragraph A."),
  ], "Match each statement with the correct person or people, A, B or C."),
  complete([
    ("Two explanations for the paradox are social comparison and ______.", ["adaptation"], "Paragraph C."),
    ("Losing a job lowers satisfaction by more than the loss of ______ explains.", ["income"], "Paragraph E."),
    ("People underestimate the cost of long ______.", ["commutes"], "Paragraph E."),
    ("New Zealand introduced a well-being ______ in 2019.", ["budget"], "Paragraph F."),
    ("Bhutan adopted Gross National ______ as a principle.", ["Happiness"], "Paragraph F."),
    ("Critics fear a state focused on happiness may become ______.", ["intrusive"], "Paragraph G."),
    ("Supporters say happiness data should ______ economic statistics.", ["complement"], "Paragraph G."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="The Humble Pencil · Saving Coral Reefs · Can Happiness Be Measured?", passages=[R1, R2, R3])

WRITING = dict(title="Household Energy Use and Traffic Problems",
  t1={"prompt": "The pie charts below show how energy was used in an average household in one country in 1990 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "pie", "title": "Household energy use (%)", "pies": [
        {"title": "1990", "slices": [["Heating", 58], ["Hot water", 22], ["Cooking", 8], ["Lighting", 6], ["Electronics", 6]]},
        {"title": "2020", "slices": [["Heating", 42], ["Hot water", 18], ["Cooking", 7], ["Lighting", 3], ["Electronics", 30]]}]}},
  t2={"prompt": "In many cities around the world, traffic congestion is becoming a serious problem.\n\nWhat are the main causes of this problem, and what measures could be taken to solve it?\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Travel and Tourism",
  p1={"topic": "travelling", "qs": ["Do you like travelling? Why or why not?", "How do you usually travel when you go on holiday?",
       "What's the most interesting place you have visited in your country?", "Do you prefer travelling alone or with others?"]},
  p2={"card": "Describe a place you visited that you would like to go back to.",
      "bullets": ["where it is", "when you went there", "what you did there"], "explain": "and explain why you would like to return."},
  p3={"topic": "tourism", "qs": ["What are the benefits of tourism for a country?", "Can tourism cause problems for local people?",
       "Why do some people prefer package holidays?", "How do you think tourism will change in the future?"]})

MOCK = mock(3, LISTENING, READING, WRITING, SPEAKING)
