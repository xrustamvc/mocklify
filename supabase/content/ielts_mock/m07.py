from kit import *

P1 = part(1, "Booking a summer camp", "You will hear a mother phoning to book a place on a children's summer camp.",
  {"A": "am_adam", "B": "bf_isabella"}, {"A": "Organiser", "B": "Mother"}, [
  ("A", "Hello, Sunrise Summer Camps, Mark speaking."),
  ("B", "Hi, I'd like to book my son onto one of your camps this summer."),
  ("A", "Lovely. How old is he?"),
  ("B", "He's nine. He'll be ten in September."),
  ("A", "Okay, so he'd be in our Explorers group, which is for children from eight to eleven. We have three camps for that age group: outdoor adventure, science and technology, and drama."),
  ("B", "He's really into building things. Is that the science one?"),
  ("A", "Yes. This year the theme is robots. The children build and program a small robot over the week, and on the last day there's a competition."),
  ("B", "He'd love that. When is it?"),
  ("A", "There are two weeks to choose from: the fourth to the eighth of August, or the eighteenth to the twenty-second."),
  ("B", "The first one, please. We're away later in August."),
  ("A", "Fine. The camp runs from nine until four each day, but we also offer early drop-off from eight o'clock, for an extra five pounds a day."),
  ("B", "I'll need that, I start work at half past eight. How much is the week itself?"),
  ("A", "It's a hundred and seventy-five pounds for the week, plus twenty-five for early drop-off, so two hundred in total."),
  ("B", "Okay. Does he need to bring lunch?"),
  ("A", "Lunch is provided, but he should bring a water bottle and a snack for the morning break. Does he have any allergies or medical needs?"),
  ("B", "He's allergic to eggs. Not seriously, but he shouldn't eat them."),
  ("A", "I'll make a note of that for the kitchen. Now, where is the camp? It's held at Greenhill Secondary School, on Oak Avenue. The entrance for the camp is the side gate, not the main entrance."),
  ("B", "Okay, side gate. Can I have his name down? It's Oliver Thorne. T, H, O, R, N, E."),
  ("A", "And your name and phone number?"),
  ("B", "I'm Clare Thorne, and my mobile is oh seven eight one five, two two three, six nine four."),
  ("A", "Great. And on the last day, families are invited to come and watch the robot competition at three o'clock."),
  ("B", "Wonderful. How do I pay?"),
  ("A", "We need a deposit of fifty pounds to secure the place, and the rest by the end of June."),
], [form("Sunrise Summer Camps — booking", [
  ("Age group: Explorers (8 to ______ years)", ["11", "eleven"], "'for children from eight to eleven'."),
  ("Camp chosen: science — theme this year is ______", ["robots"], "'This year the theme is robots.'"),
  ("Dates: 4th to ______ August", ["8th", "8", "eighth"], "'the fourth to the eighth of August'."),
  ("Early drop-off from ______ am", ["8", "eight"], "'early drop-off from eight o'clock'."),
  ("Total cost: £______", ["200", "two hundred"], "'so two hundred in total'."),
  ("Child should bring a water bottle and a ______", ["snack"], "'a water bottle and a snack for the morning break'."),
  ("Allergy: ______", ["eggs", "egg"], "'He's allergic to eggs.'"),
  ("Location: Greenhill Secondary School, ______ Avenue", ["Oak"], "'on Oak Avenue'."),
  ("Use the ______ gate", ["side"], "'The entrance for the camp is the side gate'."),
  ("Deposit: £______", ["50", "fifty"], "'a deposit of fifty pounds'."),
])])

P2 = part(2, "Volunteering at the city festival", "You will hear the coordinator of a city arts festival talking to people who have offered to volunteer.",
  {"A": "bf_emma"}, {"A": "Coordinator"}, [
  ("A", "Thank you all for coming this evening. My name's Kate, and I coordinate the volunteers for the Riverside Arts Festival. The festival runs for ten days in July, and last year more than sixty thousand people attended, so we really couldn't manage without you."),
  ("A", "Let me explain the different roles. Information stewards stand at the main entrances and help visitors find their way around. You don't need any special skills, but you do need to be comfortable standing for long periods, as the shifts are four hours."),
  ("A", "Venue assistants work inside the theatres and concert halls, checking tickets and showing people to their seats. This is ideal if you'd like to see some of the performances, since you can usually watch the show once everyone's seated."),
  ("A", "Then we need people for the children's area. This involves helping with craft activities and games. Anyone working with children will need to have a background check before the festival, which takes about three weeks, so please apply soon if you're interested."),
  ("A", "Our environment team collects recycling and helps keep the site clean. It's hard work, but it's mostly in the early morning, before the crowds arrive, so you'll have the rest of the day free."),
  ("A", "Finally, we're looking for a small number of photographers to take pictures for our website and social media. You'll need your own camera, and we'll ask you to show us some examples of your work."),
  ("A", "So what do you get in return? All volunteers receive a festival T-shirt and a free meal for every shift they work. If you complete four or more shifts, you also get two free tickets to the closing concert, which is always the highlight of the festival."),
  ("A", "Training takes place on the two Saturdays before the festival. It's compulsory for everyone, even if you've volunteered before, because the site layout changes each year. Please sign up on the form at the back of the room, and tick the roles you're interested in. We'll confirm your shifts by email at the end of June."),
], [match("Roles", [("A", "information steward"), ("B", "venue assistant"), ("C", "children's area helper"), ("D", "environment team"), ("E", "photographer")], [
    ("may be able to watch performances", "B", "'you can usually watch the show once everyone's seated'."),
    ("must provide their own equipment", "E", "'You'll need your own camera'."),
    ("works mainly early in the day", "D", "'mostly in the early morning'."),
    ("needs a check that takes several weeks", "C", "'a background check ... which takes about three weeks'."),
    ("must be able to stand for a long time", "A", "'comfortable standing for long periods'."),
  ], "Which role does each statement describe? Write the correct letter, A–E."),
  mcq([
    ("How long does the festival last?", ["one week", "ten days", "two weeks"], 1, "'The festival runs for ten days in July'."),
    ("How many people attended last year?", ["over 6,000", "over 16,000", "over 60,000"], 2, "'more than sixty thousand people attended'."),
    ("What do volunteers receive for every shift?", ["a T-shirt", "a free meal", "a concert ticket"], 1, "'a free meal for every shift they work'."),
    ("Why must experienced volunteers attend training?", ["The rules have changed.", "The site layout is different each year.", "New roles have been added."], 1, "'because the site layout changes each year'."),
    ("When will volunteers find out their shifts?", ["at the training", "at the end of June", "in July"], 1, "'We'll confirm your shifts by email at the end of June.'"),
  ]),
])

P3 = part(3, "Renewable energy on islands", "You will hear two engineering students, Ravi and Ellen, discussing their presentation with their tutor.",
  {"A": "bm_lewis", "B": "bf_emma", "C": "am_michael"}, {"A": "Ravi", "B": "Ellen", "C": "Tutor"}, [
  ("C", "So, your presentation topic is renewable energy on small islands. Why did you choose that?"),
  ("A", "Islands are interesting because they've traditionally depended on imported diesel for electricity, which is expensive and polluting. So they have strong reasons to switch."),
  ("B", "And because they're small, the changes can happen quickly, so they're a bit like a laboratory for the rest of the world."),
  ("C", "Good. Which islands are you focusing on?"),
  ("B", "We've looked at five. El Hierro in the Canary Islands combines wind power with a clever storage system: when there's too much wind, it pumps water up to a reservoir in an old volcano, and releases it through turbines when the wind drops."),
  ("A", "But it still can't cover all demand. In some years it only met about half the island's needs, so they still use diesel."),
  ("C", "What about Samsø in Denmark?"),
  ("A", "That's the famous one. What I found interesting there is that local people own most of the wind turbines, through cooperatives. So the profits stay on the island, and people were much more willing to accept the turbines."),
  ("B", "Then there's Tokelau, in the Pacific. It switched almost entirely to solar power in about two thousand twelve, very quickly, but the batteries need replacing regularly, which is costly for such a remote place."),
  ("C", "And Orkney?"),
  ("B", "Orkney actually produces more electricity than it uses, mainly from wind and tidal power. The problem is that the cable to the mainland isn't big enough to export it all, so turbines sometimes have to be switched off."),
  ("A", "And the last one is Ta'u, in American Samoa. It's interesting because the whole project was installed in just one year, but it was largely paid for by a single company, so it's not clear whether it could be copied elsewhere."),
  ("C", "That's a good range. How are you going to structure it?"),
  ("B", "We thought we'd go island by island."),
  ("C", "I'd suggest organising it by theme instead: storage, ownership, cost and so on. Otherwise it becomes a list, and the audience won't see the connections."),
  ("A", "That makes sense. And should we include a lot of technical detail?"),
  ("C", "Remember your audience will be first-year students from different departments, so keep the technical detail to a minimum and explain key terms."),
], [match("Comments", [("A", "has problems sending energy elsewhere"), ("B", "was funded mainly by one organisation"), ("C", "has local ownership of the equipment"),
                       ("D", "uses an old natural feature for storage"), ("E", "has high maintenance costs for its equipment"), ("F", "has stopped using renewable energy")], [
    ("El Hierro", "D", "Pumps water to a reservoir in an old volcano."),
    ("Samsø", "C", "'local people own most of the wind turbines'."),
    ("Tokelau", "E", "'the batteries need replacing regularly, which is costly'."),
    ("Orkney", "A", "'the cable to the mainland isn't big enough to export it all'."),
    ("Ta'u", "B", "'largely paid for by a single company'."),
  ], "What do the students say about each island? Choose FIVE answers from the box and write the correct letter, A–F."),
  mcq([
    ("Why did the students choose islands as their topic?", ["Islands have the most wind.", "Islands have strong reasons to change and can change quickly.", "Islands are easy to visit."], 1, "Expensive diesel; small so changes can happen quickly."),
    ("What is the weakness of El Hierro's system?", ["It cannot meet all demand.", "It damages the volcano.", "It is too expensive."], 0, "'it only met about half the island's needs'."),
    ("Why were people on Samsø willing to accept turbines?", ["The turbines were quiet.", "The profits stayed on the island.", "The government paid them."], 1, "'the profits stay on the island'."),
    ("How does the tutor suggest organising the presentation?", ["island by island", "by theme", "in date order"], 1, "'I'd suggest organising it by theme instead'."),
    ("What does the tutor say about technical detail?", ["Include as much as possible.", "Keep it to a minimum.", "Put it in a handout."], 1, "'keep the technical detail to a minimum'."),
  ]),
])

P4 = part(4, "How habits are formed", "You will hear part of a psychology lecture about habits.",
  {"A": "bm_george"}, {"A": "Lecturer"}, [
  ("A", "Today's lecture is about habits: the automatic behaviours that make up a large part of our daily lives. Research suggests that around forty per cent of what we do each day is not the result of conscious decisions but of habit. That includes everything from how we brush our teeth to the route we take to work."),
  ("A", "Psychologists often describe a habit as a loop with three parts. First, there's a cue, something in the environment that triggers the behaviour, such as a time of day, a place or a feeling. Then comes the routine, the behaviour itself. And finally there's a reward, which makes the brain more likely to repeat the loop in future. Over time, the brain begins to anticipate the reward as soon as it notices the cue."),
  ("A", "Brain imaging studies show that as a behaviour becomes a habit, activity shifts from the prefrontal cortex, the area involved in planning and decision-making, to a deeper structure called the basal ganglia. This is efficient, because it frees the prefrontal cortex for other tasks, but it also explains why habits are so hard to break: they no longer depend on conscious thought."),
  ("A", "How long does it take to form a habit? You may have heard that it takes twenty-one days. That number has no scientific basis. A study at University College London asked participants to adopt a new daily behaviour, such as drinking a glass of water after breakfast, and found that it took on average sixty-six days for the behaviour to become automatic, with a huge range from eighteen to two hundred and fifty-four days. Encouragingly, missing a single day did not significantly affect the process."),
  ("A", "So what does this mean in practice? One of the most effective strategies for building a new habit is to link it to an existing one, a technique sometimes called habit stacking. For example, if you want to start stretching, you might do it straight after making your morning coffee. Another strategy is to make the desired behaviour as easy as possible. People who keep fruit in a bowl on the kitchen table eat more fruit than those who keep it in the fridge."),
  ("A", "Breaking bad habits is generally harder. Simply relying on willpower tends to fail, especially when we're tired or stressed. A more successful approach is to change the environment so that the cue no longer appears. Smokers who move house, for instance, are more likely to quit successfully, because many of their old cues have disappeared. Another approach is to keep the cue and the reward but replace the routine with a healthier one, such as chewing gum instead of reaching for a cigarette."),
  ("A", "Next week, we'll look at how companies use these principles in product design, and the ethical questions that raises."),
], [form("Habits", [
  ("About ______ % of daily actions are habits.", ["40", "forty"], "'around forty per cent of what we do each day'."),
  ("The habit loop: cue, routine and ______.", ["reward"], "'And finally there's a reward'."),
  ("A cue may be a time, a place or a ______.", ["feeling"], "'such as a time of day, a place or a feeling'."),
  ("Habits move activity to the basal ______.", ["ganglia"], "'a deeper structure called the basal ganglia'."),
  ("The 21-day idea has no scientific ______.", ["basis"], "'That number has no scientific basis.'"),
  ("On average, a new habit took ______ days to become automatic.", ["66", "sixty-six"], "'on average sixty-six days'."),
  ("Missing one ______ did not harm the process.", ["day"], "'missing a single day did not significantly affect the process'."),
  ("Habit stacking: link a new habit to an ______ one.", ["existing"], "'link it to an existing one'."),
  ("Keeping fruit in a ______ on the table increases eating.", ["bowl"], "'keep fruit in a bowl on the kitchen table'."),
  ("Smokers who move ______ are more likely to quit.", ["house"], "'Smokers who move house'."),
], kind="notes", words="ONE WORD AND/OR A NUMBER")])

LISTENING = dict(title="A Summer Camp, Festival Volunteers, Island Energy and Habits", parts=[P1, P2, P3, P4])

R1 = passage("The Silk Roads", [
  ("A", "The term 'Silk Road' was invented in 1877 by the German geographer Ferdinand von Richthofen to describe the trade routes that linked China with the Mediterranean world. In reality, there was never a single road. Historians now prefer to speak of the Silk Roads, a vast network of overland and sea routes that connected East Asia, Central Asia, India, the Middle East, Africa and Europe for more than fifteen hundred years. Few merchants travelled the entire distance; instead, goods passed through many hands, changing owners at markets and caravan towns along the way. A bale of silk might be bought and sold a dozen times between its origin and its final destination, with its price rising at each stage."),
  ("B", "The network is usually said to have begun in the second century BC, when the Chinese Han dynasty sent an official named Zhang Qian on diplomatic missions to Central Asia. Zhang Qian was seeking allies against nomadic peoples who threatened China's northern borders. He failed to secure an alliance, but his reports of wealthy kingdoms to the west, and especially of the powerful horses of the Fergana Valley, encouraged the Han emperors to expand trade and build defensive walls and watchtowers to protect the routes. The journey itself was dangerous: Zhang Qian was captured on his first mission and held prisoner for around ten years before escaping and completing his travels."),
  ("C", "Silk was certainly important. The Chinese guarded the secret of silk production for centuries, and Roman writers complained that the fashion for silk clothing was draining the empire of gold. But silk was only one of countless goods. Westward-moving caravans carried paper, porcelain, tea and spices; eastward came glassware, wool, silver, horses and grapes. Many goods were luxury items, because the cost of transport over such long distances could only be justified for products that were light and valuable. Camels, which can travel for days without water and carry heavy loads across deserts, were the most important means of transport, and caravans of hundreds of animals were not unusual."),
  ("D", "Equally important was the exchange of ideas, technologies and beliefs. Buddhism spread from India to China along the Silk Roads, and later Islam spread across Central Asia. Papermaking travelled westward from China, reaching Samarkand in the eighth century; according to a popular story, Chinese prisoners captured after a battle in 751 taught the craft to local workers, although historians now believe the technique was probably known in the region earlier. From there, it spread to Baghdad and eventually to Europe, with enormous consequences for learning and administration. Musical instruments, recipes, medical knowledge and artistic styles followed the same routes, so that influences from Persia, India and Greece can be seen in the art of China, and vice versa."),
  ("E", "Cities along the routes grew wealthy and cosmopolitan. Samarkand and Bukhara, in present-day Uzbekistan, became great centres of trade, scholarship and architecture. Caravanserais, roadside inns built roughly a day's journey apart, provided travellers with shelter, water and a secure place for their animals and goods. Merchants of many origins, including Sogdians from the Samarkand region, who acted as middlemen across Central Asia, developed networks of trust that allowed credit and information to flow over great distances. Letters written by Sogdian traders in the fourth century, discovered in a watchtower in western China, reveal a world of family businesses, debts and anxious messages about political unrest."),
  ("F", "Not everything that travelled the Silk Roads was beneficial. Diseases moved along trade routes as easily as goods. The Black Death, the plague that killed perhaps a third of Europe's population in the fourteenth century, is believed by many historians to have spread westward from Central Asia along these networks, carried by fleas living on rats and other animals that accompanied caravans and ships."),
  ("G", "The importance of the overland routes declined from the fifteenth century onwards. The break-up of the Mongol Empire, which had made travel across Asia relatively safe, increased the risks for merchants, and European sailors found sea routes to India and China that allowed goods to be transported more cheaply in large ships. Today, the name has been revived by China's Belt and Road Initiative, a programme of infrastructure investment launched in 2013, which aims to strengthen links between Asia, Europe and Africa."),
], [
  tfng([
    ("The term 'Silk Road' was first used in ancient China.", "FALSE", "Paragraph A: invented in 1877 by a German geographer."),
    ("Most merchants travelled the whole route from China to Europe.", "FALSE", "Paragraph A: 'Few merchants travelled the entire distance'."),
    ("Zhang Qian succeeded in forming an alliance in Central Asia.", "FALSE", "Paragraph B: 'He failed to secure an alliance'."),
    ("Roman writers were concerned about the cost of silk to the empire.", "TRUE", "Paragraph C: draining the empire of gold."),
    ("Papermaking reached Europe before it reached Baghdad.", "FALSE", "Paragraph D: Samarkand, then Baghdad, then Europe."),
    ("Caravanserais charged high prices for accommodation.", "NOT GIVEN", "Paragraph E does not mention prices."),
  ]),
  complete([
    ("Zhang Qian reported on the fine ______ of the Fergana Valley.", ["horses"], "Paragraph B."),
    ("Long-distance trade favoured goods that were light and ______.", ["valuable"], "Paragraph C."),
    ("______ spread from India to China along the routes.", ["Buddhism"], "Paragraph D."),
    ("The ______ acted as middlemen across Central Asia.", ["Sogdians"], "Paragraph E."),
    ("The plague may have been carried by ______ on animals.", ["fleas"], "Paragraph F."),
    ("Sea routes allowed goods to be carried in large ______.", ["ships"], "Paragraph G."),
    ("The Belt and Road Initiative was launched in ______.", ["2013"], "Paragraph G."),
  ], words="ONE WORD AND/OR A NUMBER"),
])

R2 = passage("Farming Without Fields", [
  ("A", "By 2050, around two-thirds of the world's population is expected to live in cities, and feeding them will require large increases in food production. At the same time, farmland is being lost to urban growth, soil erosion and climate change. One proposed response is vertical farming: growing crops indoors, in stacked layers, under artificial light. Supporters describe it as the future of agriculture; sceptics see it as an expensive solution to a problem that could be addressed more cheaply in other ways. The first commercial vertical farms appeared in Japan and the United States in the early 2000s, and investors poured billions of dollars into the sector over the following two decades."),
  ("B", "Most vertical farms use hydroponics, a method in which plants grow with their roots in water containing dissolved nutrients rather than in soil. Some use aeroponics, in which the roots hang in the air and are sprayed with a fine mist. In either case, conditions such as temperature, humidity, light and carbon dioxide levels are controlled precisely by computers. Light-emitting diodes, or LEDs, are tuned to the particular wavelengths that plants use most efficiently, mainly red and blue, which gives many vertical farms a distinctive pink glow. Sensors monitor the plants continuously, and some farms use cameras and artificial intelligence to detect problems before they become visible to human workers."),
  ("C", "The advantages can be considerable. Because water is recycled within the system, vertical farms can use up to ninety-five per cent less water than conventional agriculture. Pesticides are rarely needed, since insects and diseases are kept out of the sealed environment. Crops can be grown all year round regardless of the weather, and because farms can be located inside or near cities, food can reach consumers within hours of harvest, reducing transport costs and waste. Supermarkets have shown particular interest, and some have installed small growing units inside their stores so that customers can pick herbs and salad themselves. Yields per square metre of floor space can be many times higher than those of a field, because plants are grown in many layers and harvested more often."),
  ("D", "The main problem is energy. In a field, sunlight is free; in a vertical farm, every photon must be produced by electricity. Lighting alone typically accounts for a large share of operating costs, and additional energy is needed for heating, cooling and ventilation. Unless that electricity comes from renewable sources, the carbon footprint of vertical farming can be higher than that of conventional agriculture, especially for crops grown in greenhouses that use natural light. High energy prices in Europe in 2022 forced several well-funded vertical farming companies to close or reduce their operations."),
  ("E", "The range of crops is also limited. Leafy greens such as lettuce, spinach and herbs are well suited to vertical farming, because they grow quickly, are compact and are sold at relatively high prices per kilogram. Staple crops such as wheat, rice and maize, which provide most of the world's calories, are a different matter. They take months to grow, need a lot of light and are cheap to buy, so producing them indoors makes little economic sense. One study calculated that growing wheat in a vertical farm would cost many times more than buying it from conventional farms."),
  ("F", "Nevertheless, the technology continues to develop. LEDs are becoming more efficient and cheaper, and robots are being used to plant, move and harvest crops, reducing labour costs. Researchers are also experimenting with breeding plant varieties specifically for indoor conditions, for example dwarf fruit trees or strawberries that produce fruit continuously. Some vertical farms are being built next to power stations or data centres so that they can use waste heat."),
  ("G", "Perhaps the most realistic view is that vertical farming will complement, rather than replace, traditional agriculture. In places with extreme climates, little farmland or high food import costs, such as Singapore and the Gulf states, it may play a significant role. Elsewhere, it is likely to remain a niche, supplying fresh salad and herbs to urban markets, while the bulk of the world's food continues to come from fields."),
], [
  headings(["Growing methods and technology", "A major drawback", "Benefits for resources and consumers", "Suitable and unsuitable crops",
            "A promising solution or an expensive one?", "Recent technical progress", "Government support for farmers", "A likely future role"], [
    ("A", "v", "Paragraph A: future of agriculture vs expensive solution."),
    ("B", "i", "Paragraph B: hydroponics, aeroponics, LEDs."),
    ("C", "iii", "Paragraph C: water, pesticides, freshness."),
    ("D", "ii", "Paragraph D: energy."),
    ("E", "iv", "Paragraph E: leafy greens vs staple crops."),
    ("F", "vi", "Paragraph F: LEDs, robots, new varieties."),
    ("G", "viii", "Paragraph G: complement rather than replace."),
  ]),
  rmcq([
    ("Why do many vertical farms have a pink glow?", ["The plants are red.", "LEDs use mainly red and blue light.", "The walls are painted pink.", "Sunlight is filtered."], 1, "Paragraph B."),
    ("Vertical farms rarely need pesticides because", ["the plants are genetically modified", "insects cannot enter", "they use aeroponics", "crops grow quickly"], 1, "Paragraph C: sealed environment."),
    ("What happened to some companies in 2022?", ["They expanded rapidly.", "They closed because of energy costs.", "They switched to wheat.", "They moved to Singapore."], 1, "Paragraph D."),
  ]),
  complete([
    ("Vertical farms may use up to ______ % less water.", ["95", "ninety-five"], "Paragraph C."),
    ("Staple crops are a problem because they are ______ to buy.", ["cheap"], "Paragraph E."),
    ("Some farms use waste heat from power stations or data ______.", ["centres", "centers"], "Paragraph F."),
  ], words="ONE WORD AND/OR A NUMBER"),
])

R3 = passage("Does Homework Work?", [
  ("A", "Few aspects of school life generate as much debate as homework. Parents complain that it takes over family evenings; teachers argue about how much to set; and students, unsurprisingly, rarely ask for more. Yet the question of whether homework actually improves learning has been studied for more than a century, and the answer turns out to depend heavily on the age of the student, the type of task and the amount of time involved."),
  ("B", "The most influential reviews of the research were carried out by the American psychologist Harris Cooper, who analysed dozens of studies in the 1980s and again in 2006. Cooper found a clear positive relationship between homework and achievement for secondary school students, especially those in the final years of school. For younger children, however, the relationship was weak or almost non-existent. Cooper suggested that young children are less able to ignore distractions at home and less skilled at studying independently, so the benefits of homework are smaller. Cooper also noted that studies relying on students' own reports of how much homework they did tended to show stronger effects than those that measured homework more objectively."),
  ("C", "More is not always better. Several studies suggest that the benefits of homework increase up to a point and then level off or even decline. One frequently cited guideline, sometimes called the 'ten-minute rule', recommends about ten minutes of homework per night for each year of school, so that a child in the first year would do ten minutes and a student in the final year would do around two hours. Research in Spain found that students who did about an hour a day performed best in mathematics and science tests, while those who did much more performed no better, and sometimes worse."),
  ("D", "The type of homework also matters. Tasks that give students practice in skills they have already learned in class, such as solving problems or reviewing vocabulary, appear to be more effective than tasks that require them to learn completely new material on their own. Research on memory supports this: retrieval practice, in which students try to recall information without looking at their notes, strengthens long-term learning more effectively than simply rereading. By contrast, homework that consists of time-consuming projects with little feedback may contribute little to learning. Teachers also report that elaborate projects are often completed largely by parents, which makes them a poor measure of what the student has actually learned."),
  ("E", "Critics of homework argue that it can harm children's well-being. A survey of students in high-achieving schools in California found that many reported high levels of stress, lack of sleep and physical symptoms such as headaches, which they attributed largely to homework. Others point out that homework can increase inequality: students whose parents have the time, education and resources to help them, and who have a quiet place to study, benefit more than those who do not. Some schools have responded by setting up homework clubs, where students can work at school with support from teachers."),
  ("F", "A number of countries and schools have experimented with reducing or abolishing homework, particularly for younger children. Finland, whose students have performed well in international comparisons, is often cited as a country where homework loads are relatively light, although many factors influence its results. In 2021, China introduced strict limits on homework for primary and lower secondary students, banning written homework entirely for the youngest children, as part of a broader attempt to reduce pressure on families. The same reforms placed restrictions on private tutoring companies, which had become a major industry, as parents competed to give their children an advantage in highly competitive examinations."),
  ("G", "The evidence, then, does not support either extreme. Homework is neither essential at every age nor useless. Its value depends on whether it is well designed, appropriate for the student's age, and followed by feedback. As Cooper himself has argued, the debate would be more productive if it focused less on whether to set homework and more on what kind of homework is worth doing."),
], [
  tfng([
    ("Research on homework only began in the last thirty years.", "NO", "Paragraph A: studied for more than a century."),
    ("Cooper found homework is most beneficial for older students.", "YES", "Paragraph B."),
    ("Very large amounts of homework always lead to better results.", "NO", "Paragraph C: benefits level off or decline."),
    ("Rereading notes is the most effective way to remember information.", "NO", "Paragraph D: retrieval practice is more effective."),
    ("Homework clubs have been shown to close the achievement gap completely.", "NOT GIVEN", "Paragraph E does not give results."),
  ], yn=True),
  rmcq([
    ("According to Cooper, why do young children benefit less from homework?", ["Their homework is too easy.", "They find it harder to study alone.", "Their parents do it for them.", "They have less time."], 1, "Paragraph B."),
    ("Under the ten-minute rule, a student in their sixth year should do about", ["10 minutes", "30 minutes", "60 minutes", "two hours"], 2, "Ten minutes per year of school."),
    ("The Californian survey found that many students", ["enjoyed homework", "suffered stress and lack of sleep", "had no homework", "preferred projects"], 1, "Paragraph E."),
    ("What does the writer say about Finland?", ["It has abolished homework.", "Its results are only due to light homework.", "It has relatively little homework.", "It gives the most homework in Europe."], 2, "Paragraph F."),
  ]),
  complete([
    ("Effective homework gives practice in skills learned in ______.", ["class"], "Paragraph D."),
    ("______ practice means recalling information without notes.", ["Retrieval"], "Paragraph D."),
    ("Homework may increase ______ between students from different backgrounds.", ["inequality"], "Paragraph E."),
    ("China banned written homework for the ______ children.", ["youngest"], "Paragraph F."),
    ("Homework is most valuable when it is followed by ______.", ["feedback"], "Paragraph G."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="The Silk Roads · Farming Without Fields · Does Homework Work?", passages=[R1, R2, R3])

WRITING = dict(title="Water Use and Free Museums",
  t1={"prompt": "The bar chart below shows the average daily water use per person in five countries in 2000 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "bar", "title": "Average daily water use per person (litres)", "unit": "litres", "categories": ["USA", "Australia", "Spain", "UK", "India"],
                "series": [{"name": "2000", "values": [380, 340, 170, 150, 90]}, {"name": "2020", "values": [310, 280, 135, 142, 110]}]}},
  t2={"prompt": "Some people believe that museums and art galleries should be free for everyone to visit. Others think visitors should pay an entrance fee.\n\nDiscuss both these views and give your own opinion.\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Friends and Friendship",
  p1={"topic": "friends", "qs": ["How often do you see your friends?", "What do you usually do together?",
       "Do you prefer having a few close friends or many friends?", "Have you kept in touch with friends from school?"]},
  p2={"card": "Describe a friend who has had an important influence on you.",
      "bullets": ["who this friend is", "how you met", "what you do together"], "explain": "and explain how this friend has influenced you."},
  p3={"topic": "friendship in modern life", "qs": ["Is it easier to make friends now than in the past?", "Can online friends be as close as friends you meet in person?",
       "Why do some friendships last a lifetime and others don't?", "Do people choose friends who are similar to themselves?"]})

MOCK = mock(7, LISTENING, READING, WRITING, SPEAKING)
