from kit import *

P1 = part(1, "Joining a running club", "You will hear a man phoning a running club to ask about joining.",
  {"A": "bf_isabella", "B": "bm_lewis"}, {"A": "Club secretary", "B": "Caller"}, [
  ("A", "Hello, Parkside Runners, Jenny speaking."),
  ("B", "Hi, I saw your poster in the library. I've just started running and I'm thinking of joining a club."),
  ("A", "Great! We have lots of beginners. Let me tell you how it works. We meet three times a week. On Tuesday evenings we do speed training on the athletics track, on Thursdays we run around the lake, and on Sunday mornings there's a longer run."),
  ("B", "Which would you recommend for a beginner?"),
  ("A", "Thursday, definitely. The lake route is flat and it's only five kilometres, and there's always a group going at a slower pace."),
  ("B", "That sounds ideal. What time does it start?"),
  ("A", "We meet at half past six outside the boathouse. In winter we start at six, because it gets dark early."),
  ("B", "And how much does it cost to join?"),
  ("A", "Membership is thirty-five pounds a year. That includes insurance, which you need if you want to take part in races. Your first three sessions are free, so you can try it before you decide."),
  ("B", "That's good. Do I need any special equipment?"),
  ("A", "Just proper running shoes. A lot of new runners get injured because they wear ordinary trainers. There's a shop on Bridge Street that gives our members ten per cent off, and they'll look at the way you run and suggest the right shoes."),
  ("B", "Bridge Street, okay. What about clothing?"),
  ("A", "Anything comfortable. But in the evenings we ask everyone to wear something bright or reflective, for safety, because part of the route is next to the road."),
  ("B", "Of course. Does the club organise any races?"),
  ("A", "Yes, we hold a ten-kilometre race every April, through the town centre. It raises money for the children's hospital. Members can enter for free, but we also need volunteers to help on the day."),
  ("B", "I'd be happy to help. Can I give you my details?"),
  ("A", "Please. What's your name?"),
  ("B", "Gareth Lloyd. That's L, L, O, Y, D."),
  ("A", "And your email?"),
  ("B", "It's g dot lloyd, eighty-two, at mailbox dot com."),
  ("A", "Lovely. I'll send you a map of the lake route. And is there anything else you'd like to know?"),
  ("B", "Is there anywhere to leave my bag?"),
  ("A", "Yes, the boathouse has lockers. You just need a one-pound coin, which you get back."),
], [form("Parkside Runners — information", [
  ("Recommended session for beginners: ______ evening", ["Thursday"], "'Thursday, definitely.'"),
  ("Length of lake route: ______ km", ["5", "five"], "'it's only five kilometres'."),
  ("Meeting place: outside the ______", ["boathouse"], "'outside the boathouse'."),
  ("Membership: £______ per year", ["35", "thirty-five"], "'thirty-five pounds a year'."),
  ("Membership includes ______", ["insurance"], "'That includes insurance'."),
  ("Number of free sessions: ______", ["3", "three"], "'Your first three sessions are free'."),
  ("Discount on shoes at a shop in ______ Street", ["Bridge"], "'There's a shop on Bridge Street'."),
  ("Evening runners must wear bright or ______ clothes", ["reflective"], "'something bright or reflective'."),
  ("Annual race in ______ raises money for a hospital", ["April"], "'a ten-kilometre race every April'."),
  ("Lockers need a £1 ______", ["coin"], "'You just need a one-pound coin'."),
])])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 380, "w": 600, "h": 40, "name": "University Road"}, {"x": 280, "y": 60, "w": 40, "h": 320}, {"x": 60, "y": 190, "w": 480, "h": 36}],
  "areas": [{"label": "Main gate", "x": 255, "y": 344, "w": 90, "h": 30}, {"label": "Library", "x": 340, "y": 240, "w": 150, "h": 90},
            {"label": "Sports field", "x": 20, "y": 20, "w": 240, "h": 150}, {"label": "Lake", "x": 360, "y": 20, "w": 200, "h": 100}],
  "blanks": [{"id": "A", "x": 200, "y": 300}, {"id": "B", "x": 120, "y": 250}, {"id": "C", "x": 560, "y": 260}, {"id": "D", "x": 380, "y": 160},
             {"id": "E", "x": 200, "y": 160}, {"id": "F", "x": 330, "y": 40}, {"id": "G", "x": 80, "y": 320}, {"id": "H", "x": 520, "y": 160}],
  "you": [300, 336]}

P2 = part(2, "University open day", "You will hear a student guide talking to visitors at a university open day.",
  {"A": "af_heart"}, {"A": "Guide"}, [
  ("A", "Hi everyone, welcome to Westfield University's open day. My name's Amy, and I'm a second-year student. I'm going to start by showing you where the main places are on the campus map, and then I'll give you some tips for the day."),
  ("A", "So, we're at the main gate, at the bottom of the map, on University Road. The main drive goes straight up from here. On your right, as you walk up, you'll see the library. It's open twenty-four hours a day during exam periods."),
  ("A", "Opposite the library, on the left of the drive, is the Student Union building. That's where today's information fair is taking place, so do go in and speak to the different clubs and societies."),
  ("A", "Halfway up, the drive is crossed by a road going left and right. If you turn left there and walk almost to the end, the science building is on your left, just before the road ends. Lots of people get lost looking for it, so look out for the big glass entrance."),
  ("A", "If you turn right instead and go to the very end of that road, you'll find the sports centre. It's at the far end, beyond the library, on the right-hand side."),
  ("A", "Now, if you carry on straight up the main drive past the crossroads, the first building on your right is the accommodation office, where you can ask about student halls. And right at the top of the drive, at the very end, is the Great Hall, where the welcome talk takes place at eleven."),
  ("A", "A few tips for the day. The subject talks are very popular, so arrive at least ten minutes early, as some rooms fill up quickly. If you want to see inside the student halls, tours leave from the accommodation office every half hour, but you need to book a place at the information desk first."),
  ("A", "Lunch is available in the Student Union, and today there's a special offer: show your open day badge and you'll get your lunch half price. Finally, there's a free shuttle bus to the train station, which leaves from the main gate every twenty minutes until six o'clock."),
], [lmap("Westfield University campus", MAP2, "ABCDEFGH", [
    ("Student Union", "A", "Opposite the library, on the left of the drive."),
    ("Science building", "B", "Turn left at the crossroads; almost at the end, on the left."),
    ("Sports centre", "C", "Turn right; at the far end beyond the library, on the right."),
    ("Accommodation office", "D", "Past the crossroads, first building on the right."),
    ("Great Hall", "F", "Right at the top of the drive, at the very end."),
  ]),
  mcq([
    ("The library is open 24 hours", ["every day", "during exam periods", "at weekends"], 1, "'open twenty-four hours a day during exam periods'."),
    ("Visitors are advised to arrive early for subject talks because", ["the rooms are hard to find", "some rooms fill up quickly", "they start before the welcome talk"], 1, "'some rooms fill up quickly'."),
    ("To join a tour of the student halls, visitors must", ["book at the information desk", "go to the Great Hall", "show their badge"], 0, "'you need to book a place at the information desk first'."),
    ("What is the special offer today?", ["a free campus map", "half-price lunch", "a free bus ticket"], 1, "'you'll get your lunch half price'."),
    ("The shuttle bus to the station runs", ["every ten minutes", "every twenty minutes", "every thirty minutes"], 1, "'every twenty minutes until six o'clock'."),
  ]),
])

P3 = part(3, "A business case study", "You will hear two business students, Leo and Grace, discussing a case study with their tutor.",
  {"A": "am_adam", "B": "bf_emma", "C": "bm_george"}, {"A": "Leo", "B": "Grace", "C": "Tutor"}, [
  ("C", "So, you've chosen the case study of the small bakery chain. Why that one?"),
  ("B", "Mainly because it's local, so we could actually interview the owner. Most of the other case studies are about big international companies."),
  ("A", "And it's interesting because they grew from one shop to twelve in about six years, which is quite fast for a food business."),
  ("C", "What do you think was the main reason for their success?"),
  ("A", "I'd have said their marketing, because they're very active on social media."),
  ("B", "But when we interviewed the owner, she said it was really about choosing the right locations. Every new shop is near a train station, where people buy breakfast on the way to work."),
  ("C", "That's a good example of why primary research matters. What challenges did they face?"),
  ("B", "The biggest one was finding skilled bakers. They had to set up their own training scheme in the end."),
  ("A", "And rising energy costs, of course. Ovens use a lot of electricity."),
  ("C", "How are you going to present all this?"),
  ("B", "We thought we'd start with a timeline of the company's growth, and then do a SWOT analysis."),
  ("C", "Fine, but don't spend too long describing the history. The marks are for analysis."),
  ("A", "Okay. We also wanted to make some recommendations for the future. We've got a few ideas."),
  ("C", "Go on, let's hear them."),
  ("A", "First, opening a shop in the airport. It would be very expensive, though, because the rent is so high."),
  ("B", "Second, selling online, with home delivery. The problem is that fresh bread doesn't travel well, so the quality might suffer."),
  ("A", "Third, a loyalty card. That's cheap and easy to introduce, and the customers we spoke to really liked the idea."),
  ("B", "Fourth, offering bakery courses for the public on Sunday afternoons. That could bring in extra money, but they'd need more staff, and they're already struggling to find enough."),
  ("A", "And finally, supplying cafés and restaurants with bread. They've actually already started doing this on a small scale, so it's not a new idea."),
  ("C", "Good. In your report, you'll need to say which one you'd prioritise and why."),
], [mcq([
    ("Why did the students choose this case study?", ["It was the shortest.", "They could interview the owner.", "The tutor recommended it."], 1, "'it's local, so we could actually interview the owner'."),
    ("According to the owner, the company succeeded mainly because of", ["its social media marketing", "the locations of its shops", "the low prices of its products"], 1, "'it was really about choosing the right locations'."),
    ("What was the company's biggest challenge?", ["finding skilled staff", "high rents", "competition from supermarkets"], 0, "'The biggest one was finding skilled bakers.'"),
    ("The tutor advises the students to", ["include more history", "focus on analysis", "add more interviews"], 1, "'The marks are for analysis.'"),
    ("In their report, the students must explain", ["how much each idea would cost", "which recommendation should come first", "what the owner thinks of their ideas"], 1, "'you'll need to say which one you'd prioritise and why'."),
  ]),
  match("Comments", [("A", "would cost a lot to set up"), ("B", "might reduce the quality of the product"), ("C", "is popular with customers"),
                     ("D", "has already been tried"), ("E", "would require extra employees"), ("F", "is against local regulations")], [
    ("a shop at the airport", "A", "'very expensive ... because the rent is so high'."),
    ("online sales", "B", "'fresh bread doesn't travel well, so the quality might suffer'."),
    ("a loyalty card", "C", "'the customers we spoke to really liked the idea'."),
    ("bakery courses", "E", "'they'd need more staff'."),
    ("supplying cafés", "D", "'They've actually already started doing this'."),
  ], "What do the students say about each recommendation? Choose the correct letter, A–F."),
])

P4 = part(4, "Noise in the ocean", "You will hear part of a lecture on marine biology about the effects of noise in the ocean.",
  {"A": "bf_emma"}, {"A": "Lecturer"}, [
  ("A", "Today I want to talk about a form of pollution that, until quite recently, received very little attention: noise in the ocean. We tend to think of the sea as a silent world, but in fact sound travels about four and a half times faster in water than in air, and over much greater distances. For many marine animals, sound is far more important than sight, because light disappears only a short distance below the surface."),
  ("A", "Whales and dolphins in particular use sound for almost everything. They communicate with each other, find food and navigate using a system called echolocation, in which they produce clicks and listen to the echoes that bounce back from objects. Some large whales produce low-frequency calls that can be heard hundreds of kilometres away."),
  ("A", "So what are the main sources of human noise? The most widespread is shipping. The engines and especially the propellers of large cargo ships produce a constant low-frequency noise, and because shipping has increased enormously, background noise levels in some ocean areas have doubled every decade since the nineteen sixties. Other sources are more intense but less frequent: the air guns used in oil and gas exploration, which fire loud pulses of sound into the seabed, military sonar, and the construction of offshore wind farms, where huge posts are hammered into the sea floor."),
  ("A", "What are the effects? At the extreme, very loud noise can cause physical injury. Several mass strandings of beaked whales have been linked to naval exercises using sonar. More commonly, noise causes changes in behaviour. Whales may stop feeding, leave important habitats or change their calls. Researchers have found that some whales call louder in noisy areas, rather as people raise their voices in a busy restaurant, and that this probably uses extra energy."),
  ("A", "Noise can also mask important sounds. If a young fish cannot hear the sounds of a healthy coral reef, it may be unable to find a place to settle. In one experiment, researchers played recordings of healthy reef sounds through underwater speakers on damaged reefs, and found that twice as many young fish arrived."),
  ("A", "The good news is that, unlike chemical pollution, noise stops as soon as its source is removed. There are practical solutions. Ships can be designed with quieter propellers, and simply reducing speed by around ten per cent can cut noise significantly, as well as saving fuel. During the construction of wind farms, a 'bubble curtain', a ring of air bubbles around the work site, can absorb much of the sound. Several countries have also introduced rules limiting noisy activities during the breeding season of sensitive species."),
], [form("Noise in the ocean", [
  ("Sound travels about 4.5 times faster in ______ than in air.", ["water"], "'sound travels about four and a half times faster in water than in air'."),
  ("Echolocation: animals produce ______ and listen to echoes.", ["clicks"], "'they produce clicks and listen to the echoes'."),
  ("The most widespread source of noise is ______.", ["shipping"], "'The most widespread is shipping.'"),
  ("Noise comes especially from ships' ______.", ["propellers"], "'especially the propellers of large cargo ships'."),
  ("Oil and gas exploration uses air ______.", ["guns"], "'the air guns used in oil and gas exploration'."),
  ("Strandings of beaked whales are linked to military ______.", ["sonar"], "'naval exercises using sonar'."),
  ("In noisy areas, some whales call ______.", ["louder"], "'some whales call louder in noisy areas'."),
  ("Recordings of healthy reefs attracted twice as many young ______.", ["fish"], "'twice as many young fish arrived'."),
  ("Reducing ship ______ by 10% cuts noise and saves fuel.", ["speed"], "'simply reducing speed by around ten per cent'."),
  ("A bubble ______ can absorb sound around construction sites.", ["curtain"], "'a bubble curtain'."),
], kind="notes", words="ONE WORD ONLY")])

LISTENING = dict(title="A Running Club, a University Open Day, a Bakery Case Study and Ocean Noise", parts=[P1, P2, P3, P4])

R1 = passage("The Tin Can", [
  ("A", "In 1795, the French government, struggling to feed its armies during a series of long wars, offered a prize of 12,000 francs to anyone who could invent a reliable method of preserving food. Soldiers on long campaigns lived on dried and salted provisions, which often went bad, and more soldiers were dying from disease and poor nutrition than in battle. The prize was eventually won by Nicolas Appert, a Parisian confectioner and brewer who had spent around fifteen years experimenting with food preservation in his workshop near the capital. He had tried preserving almost everything, from soups and vegetables to fruit juices and dairy products, and kept careful notes of which methods failed."),
  ("B", "Appert's method was to seal food in thick glass bottles, stopped with cork and wax, and then heat the bottles in boiling water for several hours. He did not understand why this worked; the role of bacteria in decay would not be explained until Louis Pasteur's research in the 1860s. Appert simply observed that food treated in this way stayed edible for months, and in some cases years. In 1810 he published a book describing his method, partly as a condition of receiving the prize, and opened what is often described as the world's first commercial canning factory. Naval officers who tested his bottled food on long voyages reported that vegetables and meat remained in good condition after several months at sea."),
  ("C", "Glass, however, had obvious disadvantages: it was heavy and broke easily, which made it unsuitable for armies and navies. In the same year that Appert published his book, an Englishman named Peter Durand was granted a patent for preserving food in containers made of tin-coated iron. Durand himself never manufactured cans; he sold the patent to two businessmen, Bryan Donkin and John Hall, who set up a factory in London in 1813. Their first major customer was the Royal Navy, and canned meat soon became part of the supplies carried on long voyages of exploration. A can of roast veal taken on an expedition to the Arctic in 1824 was opened more than a century later and found to be still safe to eat, although its taste was reported to be unremarkable."),
  ("D", "Early cans were very different from those we know today. They were made by hand, and a skilled worker could produce only around ten a day. Each can had to be cut, shaped and sealed with lead solder, and the walls were so thick that they weighed more than the food inside. Bizarrely, the can opener was not invented until almost fifty years after the can itself. Instructions on early cans advised users to cut around the top with a chisel and hammer, and soldiers were known to open them with knives, bayonets or even by firing at them. The first openers, patented in the 1850s, were awkward and dangerous to use, and the familiar design with a turning wheel did not appear until the 1920s."),
  ("E", "Canned food was not always safe. Poor sealing allowed bacteria to enter, and the lead used in soldering could leak into the food. Some historians have suggested that lead poisoning from badly made cans may have contributed to the deaths of all 129 members of the Franklin expedition, which disappeared while searching for a route through the Arctic in the 1840s, although this theory remains disputed. Over the following decades, manufacturing improved and machines took over much of the work, so that by the 1880s a factory could produce thousands of cans an hour. Laws introduced in several countries also began to set standards for the quality of canned goods and to require accurate labelling of their contents."),
  ("F", "As cans became cheaper, they transformed the diet of ordinary people. Foods that had once been available only in season or in certain regions, such as fish, fruit and vegetables, could now be eaten all year round and transported across the world. Canned meat from Argentina and Australia, and canned salmon from North America, became common in European kitchens. In the twentieth century, canned food was essential to soldiers in both world wars, and the familiar tins of soup, beans and tomatoes became symbols of modern convenience."),
  ("G", "Today, around 200 billion food and drink cans are produced every year. Most are made of steel or aluminium, and the latter can be recycled indefinitely without losing quality. Critics have raised concerns about chemicals in the plastic linings of some cans, and fresh and frozen foods have taken much of the market. Yet the basic principle remains exactly the one discovered by Appert more than two centuries ago: seal the food, heat it, and keep the air out."),
], [
  tfng([
    ("The French government's prize was offered to help feed its soldiers.", "TRUE", "Paragraph A."),
    ("Appert understood that bacteria caused food to decay.", "FALSE", "Paragraph B: 'He did not understand why this worked'."),
    ("Durand produced large numbers of cans in his own factory.", "FALSE", "Paragraph C: 'Durand himself never manufactured cans'."),
    ("The Royal Navy refused to use canned food at first.", "FALSE", "Paragraph C: the Navy was their 'first major customer'."),
    ("The can opener was invented by a soldier.", "NOT GIVEN", "Paragraph D says when, not who."),
    ("It has been proven that lead from cans killed the Franklin expedition.", "FALSE", "Paragraph E: 'this theory remains disputed'."),
  ]),
  complete([
    ("Appert's first containers were made of ______.", ["glass"], "Paragraph B."),
    ("Durand's containers were made of iron coated with ______.", ["tin"], "Paragraph C."),
    ("An early worker could make about ______ cans a day.", ["ten", "10"], "Paragraph D."),
    ("Instructions said to open cans with a ______ and hammer.", ["chisel"], "Paragraph D."),
    ("Canned ______ from North America became common in Europe.", ["salmon"], "Paragraph F."),
    ("______ can be recycled without losing quality.", ["aluminium", "aluminum"], "Paragraph G."),
    ("Some people worry about chemicals in the plastic ______ of cans.", ["linings"], "Paragraph G."),
  ], words="ONE WORD AND/OR A NUMBER"),
])

R2 = passage("The Problem of Microplastics", [
  ("A", "Plastic is one of the most useful materials ever invented, but its durability has become a serious problem. Most plastics do not biodegrade; instead, exposed to sunlight, waves and heat, they break into ever smaller pieces. Particles smaller than five millimetres are known as microplastics, and they are now found almost everywhere scientists look: in the deepest ocean trenches, in Arctic ice, in the air of remote mountains, in drinking water and in human blood. It is estimated that the oceans alone contain more than 170 trillion plastic particles. Because the particles are so small, they are invisible to the naked eye, and for a long time their presence went largely unnoticed even by scientists who studied ocean pollution."),
  ("B", "Microplastics come from two main sources. Primary microplastics are manufactured at a small size, for example the tiny beads that were once added to face scrubs and toothpaste, or the pellets used as raw material in plastic factories, which are sometimes spilled during transport. Secondary microplastics are produced when larger items, such as bottles, bags and fishing nets, break down. Two sources that surprise many people are car tyres, which shed particles as they wear on roads, and synthetic clothing: a single wash of polyester or nylon clothes can release hundreds of thousands of fibres, many of which pass through water treatment plants and reach rivers and the sea. Paint from buildings, ships and road markings is a further source that has only recently been recognised."),
  ("C", "The effects on wildlife are still being investigated. Many animals, from tiny plankton to whales, swallow microplastics, either by mistake or because the particles are covered in algae that smell like food. In laboratory studies, some species exposed to high concentrations grew more slowly, reproduced less successfully or showed signs of inflammation. However, critics point out that the concentrations used in experiments are often much higher than those found in the environment, so the real-world impact may be smaller than these results suggest. Long-term studies of wild populations, which would provide stronger evidence, are difficult and expensive to carry out, and few have yet been completed."),
  ("D", "There is also concern that microplastics can carry other pollutants. Their surfaces attract chemicals such as pesticides and industrial compounds, which may then be released inside the bodies of animals that eat them. Microplastics can also transport bacteria and other organisms over long distances, potentially spreading diseases or invasive species to new environments. Scientists have even given a name to the communities of microbes that live on floating plastic, calling them the 'plastisphere'."),
  ("E", "What about human health? We take in microplastics through food, especially shellfish, which are eaten whole, through drinking water, and simply by breathing indoor air, where fibres from carpets and clothing are common. One widely reported study suggested that the average person might consume about five grams of plastic a week, the weight of a credit card, though later researchers argued that this figure was greatly exaggerated. At present, there is no clear evidence of harm to people at typical levels of exposure, but scientists stress that research is at an early stage and that the long-term effects are unknown."),
  ("F", "Some measures have already been taken. Many countries, including the United Kingdom and the United States, have banned microbeads in cosmetics, and the European Union has restricted intentionally added microplastics in a range of products. Washing machine manufacturers are developing filters to capture fibres, and France has passed a law requiring all new machines to include them. Researchers are also working on road surfaces and tyres that produce fewer particles. In addition, several beach-cleaning and river-cleaning projects have been launched, although these mainly target larger items before they break down."),
  ("G", "Most experts agree, however, that the only lasting solution is to reduce the amount of plastic entering the environment in the first place. Once microplastics are in the ocean, removing them is practically impossible, since they are mixed with plankton and other living things of similar size. This means improving waste collection, especially in countries where much rubbish is dumped or burned, designing products that last longer and can be recycled more easily, and, perhaps most difficult of all, changing the habits of consumers who have grown used to the convenience of disposable plastic."),
], [
  matchinfo("ABCDEFG", [
    ("an example of a law that applies to household appliances", "F", "France requires filters on new washing machines."),
    ("a reason why some laboratory results may be misleading", "C", "Concentrations are higher than in the environment."),
    ("a claim about human consumption that was later questioned", "E", "Five grams a week — 'greatly exaggerated'."),
    ("a list of places where microplastics have been found", "A", "Ocean trenches, Arctic ice, air, blood."),
    ("an explanation of why cleaning up the ocean is not realistic", "G", "Mixed with plankton of similar size."),
    ("a way in which microplastics may move living organisms around", "D", "Transport bacteria and invasive species."),
  ]),
  rmcq([
    ("Which of these is an example of a primary microplastic?", ["a broken fishing net", "a bead in toothpaste", "a fibre from old carpet", "a piece of a plastic bag"], 1, "Paragraph B: manufactured at small size."),
    ("Why do some animals eat microplastics deliberately?", ["They are brightly coloured.", "They smell like food.", "They are soft.", "They float near the surface."], 1, "Paragraph C: covered in algae that smell like food."),
    ("Shellfish are a significant source of microplastics for humans because", ["they live near cities", "they are eaten whole", "they are farmed", "they are cooked in plastic"], 1, "Paragraph E."),
    ("What is the writer's view of the evidence on human health?", ["Harm has been clearly proven.", "There is no need for further research.", "It is too early to be sure.", "The risks are greater than for animals."], 2, "Paragraph E: 'research is at an early stage'."),
  ]),
  complete([
    ("Car ______ release particles as they wear.", ["tyres", "tires"], "Paragraph B."),
    ("Washing synthetic clothes releases large numbers of ______.", ["fibres", "fibers"], "Paragraph B."),
    ("Microplastics can attract chemicals such as ______.", ["pesticides"], "Paragraph D."),
  ], words="ONE WORD ONLY"),
])

R3 = passage("Learning Languages in Later Life", [
  ("A", "It is widely believed that children learn languages more easily than adults. Parents who move abroad often notice that their young children pick up the new language quickly and speak it without an accent, while they themselves struggle for years. Many adults, as a result, never attempt to learn a new language at all, assuming that they have simply left it too late. This observation has given rise to the idea of a 'critical period', a window in early life after which it becomes much harder, or even impossible, to achieve native-like command of a language. But a closer look at the research suggests that the picture is more complicated, and in some ways more encouraging for older learners."),
  ("B", "The idea of a critical period was popularised in the 1960s by the neurologist Eric Lenneberg, who argued that the brain loses flexibility around puberty. Evidence for this comes mainly from studies of immigrants. In a large study published in 2018, researchers at MIT analysed online grammar tests taken by around 670,000 people and concluded that the ability to learn grammar to a native level remains strong until about the age of seventeen or eighteen, and then declines. However, the same study found that people who started later could still reach very high levels of proficiency."),
  ("C", "There are important differences between how children and adults learn. Young children learn implicitly, absorbing patterns from huge amounts of exposure without being aware of the rules. Adults, by contrast, tend to learn explicitly: they can understand grammatical explanations, use dictionaries and apply strategies. In the early stages, this gives adults an advantage. Several studies comparing children and adults in the same classroom have found that adults and older children make faster progress at first, and that younger children only overtake them after several years of immersion. In other words, the advantage of starting young seems to depend on the amount of time spent with the language, something that is much easier for a child at school than for an adult with a job and a family."),
  ("D", "Pronunciation is the area where age seems to matter most. Very few people who start learning a language after their early teens lose their foreign accent completely. Yet this matters less than is often assumed. Researchers distinguish between accent and intelligibility, that is, how easily a speaker can be understood. Many speakers with a noticeable accent are perfectly easy to understand, and some linguists argue that teachers spend too much time trying to eliminate accents rather than working on the features that actually cause misunderstanding. Stress and rhythm, for example, often have a greater effect on whether a listener understands than the exact pronunciation of individual sounds."),
  ("E", "Learning a language later in life may also have benefits that go beyond communication. A number of studies have suggested that bilingual people develop the symptoms of dementia, on average, four to five years later than monolingual people, although other studies have failed to find this effect, and the debate continues. More consistently, research has shown that older adults who take language classes report improved mood and confidence, and that the social contact involved in group classes is itself beneficial."),
  ("F", "Motivation appears to be one of the most important factors in adult success. Adults who learn because they need the language for work, or because they want to communicate with family members or a partner, tend to persist longer than those with vaguer goals. Anxiety, on the other hand, can be a major obstacle. Many adults are afraid of making mistakes or appearing foolish, and this can stop them from speaking, which is precisely the practice they need. Interestingly, older learners often report feeling more anxious than younger adults, even when their actual level is similar, perhaps because they expect to find learning difficult. Teachers of adult learners therefore emphasise creating a relaxed environment where mistakes are treated as a normal part of learning."),
  ("G", "The overall message, then, is not that adults cannot learn languages, but that they learn them differently. Starting early has advantages, particularly for pronunciation, but late starters can reach high levels, especially if they are motivated, receive plenty of exposure and are willing to speak even when they are unsure. As one researcher put it, the best age to start learning a language is now."),
], [
  tfng([
    ("Lenneberg believed the brain becomes less flexible around puberty.", "YES", "Paragraph B."),
    ("The MIT study found that people who start after eighteen cannot become highly proficient.", "NO", "Paragraph B: they 'could still reach very high levels of proficiency'."),
    ("Adults usually make faster progress than young children at the beginning.", "YES", "Paragraph C."),
    ("Teachers should spend more time removing learners' accents.", "NO", "Paragraph D: linguists argue they spend too much time on this."),
    ("All studies agree that bilingualism delays dementia.", "NO", "Paragraph E: 'other studies have failed to find this effect'."),
    ("Adult language classes are more expensive than children's classes.", "NOT GIVEN", "Cost is not mentioned."),
  ], yn=True),
  headings(["Doubts about the critical period", "Two different ways of learning", "Accent versus being understood",
            "Possible health and social benefits", "The influence of feelings and goals", "Why children dislike lessons", "An encouraging conclusion"], [
    ("C", "ii", "Paragraph C: implicit versus explicit learning."),
    ("D", "iii", "Paragraph D: accent and intelligibility."),
    ("E", "iv", "Paragraph E: dementia, mood and social contact."),
    ("F", "v", "Paragraph F: motivation and anxiety."),
    ("G", "vii", "Paragraph G: 'the best age to start ... is now'."),
  ]),
  complete([
    ("Children learn ______, without knowing the rules.", ["implicitly"], "Paragraph C."),
    ("Speakers with an accent can still have good ______.", ["intelligibility"], "Paragraph D."),
    ("Fear of mistakes, or ______, can stop adults from speaking.", ["anxiety"], "Paragraph F."),
  ], words="ONE WORD ONLY", what="summary"),
])

READING = dict(title="The Tin Can · Microplastics · Learning Languages in Later Life", passages=[R1, R2, R3])

WRITING = dict(title="Cinema Attendance and Funding for Sport",
  t1={"prompt": "The table below shows the average number of times per year that people in different age groups went to the cinema in one country in 2000, 2010 and 2020.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "table", "title": "Average cinema visits per person per year", "columns": ["Age group", "2000", "2010", "2020"],
                "rows": [["15–24", "9.2", "7.8", "3.1"], ["25–34", "6.5", "6.9", "2.8"], ["35–49", "4.1", "4.6", "2.0"], ["50–64", "2.3", "3.2", "1.5"], ["65+", "1.0", "1.9", "0.9"]]}},
  t2={"prompt": "Some people think that governments should spend money on supporting top athletes to win international competitions. Others believe this money should be used to encourage ordinary people to take part in sport.\n\nDiscuss both these views and give your own opinion.\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

SPEAKING = dict(title="Sport and Exercise",
  p1={"topic": "sport", "qs": ["Do you play any sports?", "What sports are popular in your country?",
       "Did you do much sport at school?", "Do you prefer watching sport or playing it?"]},
  p2={"card": "Describe a sporting event you watched or took part in.",
      "bullets": ["what the event was", "where and when it took place", "who you were with"], "explain": "and explain why you remember this event."},
  p3={"topic": "sport and society", "qs": ["Why do you think some people don't do any exercise?", "Should professional athletes be paid so much money?",
       "How can governments encourage people to be more active?", "Do international sporting events bring countries together?"]})

MOCK = mock(4, LISTENING, READING, WRITING, SPEAKING)
