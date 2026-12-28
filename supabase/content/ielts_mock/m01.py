from kit import *

# ═════════════════════ LISTENING ═════════════════════
P1 = part(1, "Hiring a bicycle", "You will hear a woman phoning a bicycle hire company to book bicycles for a family holiday.",
  {"A": "bm_george", "B": "bf_emma"}, {"A": "Assistant", "B": "Customer"}, [
  ("A", "Good afternoon, Greenway Cycle Hire. Martin speaking. How can I help?"),
  ("B", "Hi. I'm coming to the area on holiday next month with my family, and we'd like to hire some bikes for a few days."),
  ("A", "No problem at all. Let me take some details. Could I have your surname, please?"),
  ("B", "Yes, it's Kowalczyk. That's K, O, W, A, L, C, Z, Y, K."),
  ("A", "Thank you. And how many bikes will you need?"),
  ("B", "Well, there are four of us, but my youngest is only three, so I think we'll need three adult bikes and a child seat."),
  ("A", "We don't actually fit seats any more. Most families take a trailer instead. It attaches to the back of an adult bike, and it's much safer."),
  ("B", "Oh, I didn't know that. Yes, a trailer then."),
  ("A", "Great. And which dates are you looking at?"),
  ("B", "We arrive on the fourteenth of August, but we'd like the bikes from the fifteenth, for four days."),
  ("A", "So that's the fifteenth to the eighteenth. Let me check... yes, that's fine. Now, the adult bikes are twelve pounds a day each."),
  ("B", "Twelve? The website said ten."),
  ("A", "Ten is our winter price, I'm afraid. In August it's twelve. But if you hire for four days or more, you get the fourth day free."),
  ("B", "Oh, that helps. And the trailer?"),
  ("A", "That's a flat fee of fifteen pounds for the whole hire, however many days."),
  ("B", "Fine. Do you deliver the bikes, or do we collect them?"),
  ("A", "We deliver free of charge within five miles of the shop. Where are you staying?"),
  ("B", "At a cottage on Mill Road. It's called Rose Cottage."),
  ("A", "Mill Road is about three miles away, so delivery is free. We'll bring them at nine in the morning."),
  ("B", "Perfect. Do we need to bring anything ourselves?"),
  ("A", "Helmets are included. The only thing we ask is that you bring some form of identification when we deliver, a passport or a driving licence. Oh, and we'd recommend bringing a lock. We do hire them, but people often prefer their own."),
  ("B", "Right. And is there a deposit?"),
  ("A", "Yes, fifty pounds, which you get back when we collect the bikes, as long as there's no damage. We take that by card."),
  ("B", "That's fine. Can I give you a phone number in case there's any problem?"),
  ("A", "Please."),
  ("B", "It's oh seven seven nine four, three six two, five one eight."),
  ("A", "Lovely. And just one last thing: how did you hear about us?"),
  ("B", "A friend recommended you. She hired from you last summer and said the bikes were brilliant."),
  ("A", "That's nice to hear. Right, I'll send you an email confirmation today."),
], [form("Greenway Cycle Hire — booking form", [
  ("Surname: ______", ["Kowalczyk"], "She spells it: K, O, W, A, L, C, Z, Y, K."),
  ("Equipment: three adult bikes and a ______ (for a young child)", ["trailer"], "Seats are no longer fitted; she chooses a trailer."),
  ("Hire period: 15th to ______ August", ["18th", "18", "eighteenth"], "'So that's the fifteenth to the eighteenth.'"),
  ("Price per adult bike: £______ a day", ["12", "twelve"], "Ten is the winter price; in August it is twelve."),
  ("Offer: the ______ day is free", ["fourth", "4th"], "'you get the fourth day free'."),
  ("Trailer fee: £______ for the whole hire", ["15", "fifteen"], "A flat fee of fifteen pounds."),
  ("Delivery address: Rose Cottage, ______ Road", ["Mill"], "'At a cottage on Mill Road.'"),
  ("Customer must show ______ on delivery", ["identification", "ID", "identity"], "'bring some form of identification'."),
  ("Deposit: £______ (paid by card)", ["50", "fifty"], "'Yes, fifty pounds'."),
  ("Heard about the company from a ______", ["friend"], "'A friend recommended you.'"),
])])

MAP2 = {"w": 600, "h": 420,
  "roads": [{"x": 0, "y": 186, "w": 600, "h": 44, "name": "Harbour Road"}, {"x": 278, "y": 230, "w": 44, "h": 190}],
  "paths": [{"pts": [[300, 186], [300, 120], [460, 120], [460, 60]]}],
  "areas": [{"label": "Main entrance", "x": 250, "y": 386, "w": 100, "h": 30}, {"label": "Harbour", "x": 0, "y": 0, "w": 230, "h": 120},
            {"label": "Car park", "x": 420, "y": 270, "w": 160, "h": 110}, {"label": "Lighthouse", "x": 500, "y": 30, "w": 80, "h": 70}],
  "blanks": [{"id": "A", "x": 200, "y": 330}, {"id": "B", "x": 370, "y": 330}, {"id": "C", "x": 70, "y": 270}, {"id": "D", "x": 330, "y": 150},
             {"id": "E", "x": 400, "y": 60}, {"id": "F", "x": 520, "y": 150}, {"id": "G", "x": 230, "y": 150}, {"id": "H", "x": 150, "y": 380}],
  "you": [300, 378]}

P2 = part(2, "Seaview Maritime Museum", "You will hear a guide giving information to a group of visitors at a maritime museum.",
  {"A": "bf_isabella"}, {"A": "Guide"}, [
  ("A", "Good morning, and welcome to the Seaview Maritime Museum. I'm Laura, and I'll be telling you about the site before you explore on your own. We're standing just inside the main entrance, at the bottom of your map."),
  ("A", "Let's start with the buildings near us. If you walk up the path from the entrance towards Harbour Road, the first building on your left is the ticket office, where you can also hire audio guides. Opposite it, on the right-hand side of the path, is the café. It's run by local volunteers, and all the profits go to the museum."),
  ("A", "When you reach Harbour Road, turn left and walk along it. At the far end, just before the road bends, you'll see the boat-building workshop on your left, on the same side as the entrance. You can watch craftsmen repairing traditional wooden boats there most afternoons."),
  ("A", "Now, cross Harbour Road from the end of our path, and you'll find the main gallery directly ahead of you, slightly to the right of the path. That's where our permanent collection is. To the left of the main gallery, facing the harbour, is the shop, which sells books and maps as well as souvenirs."),
  ("A", "If you follow the path past the main gallery and up towards the lighthouse, the last building before the lighthouse is the children's discovery centre. It's on the left of the path, and it's very popular, so you may have to wait at weekends."),
  ("A", "A few practical points. The museum opened in nineteen seventy-four in what was once a fish market, and the main gallery still has the original stone floor, so wear comfortable shoes. Photography is allowed everywhere except in the special exhibition room, because some of the documents there are very old and can be damaged by flash."),
  ("A", "This year's special exhibition is about women who worked in the fishing industry. It's free for members, but other visitors pay an extra three pounds. Many people ask if they can climb the lighthouse. I'm afraid it's closed for repairs this season. It should reopen next spring."),
  ("A", "Finally, there's a short film about the history of the harbour, which runs every half hour in the main gallery. It's about twenty minutes long and it's a good introduction, so I'd suggest watching it first. Enjoy your visit."),
], [lmap("Seaview Maritime Museum", MAP2, "ABCDEFGH", [
    ("Ticket office", "A", "First building on the left of the path from the entrance."),
    ("Café", "B", "Opposite the ticket office, on the right of the path."),
    ("Boat-building workshop", "C", "Turn left along Harbour Road; at the far end, on the entrance side."),
    ("Main gallery", "D", "Across the road, directly ahead, slightly to the right of the path."),
    ("Shop", "G", "To the left of the main gallery, facing the harbour."),
  ]),
  mcq([
    ("What was the museum building originally used as?", ["a fish market", "a boat factory", "a customs office"], 0, "'in what was once a fish market'."),
    ("Why is photography not allowed in the special exhibition room?", ["The objects are on loan from other museums.", "Flash may damage old documents.", "Visitors complained about the noise."], 1, "Some documents are very old and can be damaged by flash."),
    ("What does the guide say about the lighthouse?", ["It can only be visited with a guide.", "It is closed this season.", "It costs extra to climb."], 1, "'it's closed for repairs this season'."),
    ("Who pays extra for the special exhibition?", ["children", "visitors who are not members", "groups of more than ten"], 1, "Free for members; other visitors pay three pounds."),
    ("The guide recommends that visitors first", ["watch a film", "visit the shop", "join a guided tour"], 0, "'I'd suggest watching it first.'"),
  ]),
])

P3 = part(3, "A presentation on urban beekeeping", "You will hear two students, Owen and Priya, discussing a presentation they are preparing for their environmental science course.",
  {"A": "bm_lewis", "B": "bf_emma"}, {"A": "Owen", "B": "Priya"}, [
  ("A", "So, Priya, we need to decide how to structure the presentation on urban beekeeping. Have you had a chance to look at the survey results?"),
  ("B", "I have. The most surprising thing for me was how few beekeepers actually sell their honey. I'd assumed most of them did it as a small business."),
  ("A", "Me too. But only about one in ten sell any at all. Most give it to friends and family. I think the main reason people start is actually educational, especially for families with children."),
  ("B", "Hmm, the survey suggests otherwise. The top reason given was helping the environment. Education came third, after relaxation."),
  ("A", "Fair enough. We should mention that. What about the problems they reported?"),
  ("B", "Complaints from neighbours were less common than I expected. The biggest issue was actually finding enough flowers for the bees within a short distance, particularly in the city centre."),
  ("A", "That links nicely to the research on rooftop gardens. Should we talk about that?"),
  ("B", "Yes, but briefly. We've only got fifteen minutes. I think the bigger point is that some researchers argue there may now be too many hives in some cities, so honeybees compete with wild bees for food."),
  ("A", "Right, that's an important argument. It changes the message from 'everyone should keep bees' to 'plant more flowers instead'."),
  ("B", "Exactly. Now, how shall we divide the sources? I've grouped the main ones."),
  ("A", "Go on."),
  ("B", "The article by Henderson is mainly about the history of beekeeping in cities, so I think it's background rather than evidence. Can you summarise that one?"),
  ("A", "Sure. And the Malik study?"),
  ("B", "That's the one with the strongest data. They counted wild bees in thirty parks over five years. We should definitely use their charts."),
  ("A", "And Okafor's report was the one on the economics, wasn't it?"),
  ("B", "Yes, but I found the methods quite weak. They only interviewed twelve beekeepers, so I don't think we can rely on it."),
  ("A", "What about the city council guidelines?"),
  ("B", "They're useful for the practical side, the rules about where hives can be placed, but they're a bit out of date. They were written before the new regulations."),
  ("A", "And finally the Lindqvist paper. I really liked that because it suggests a solution, limiting the number of hives in each district."),
  ("B", "Agreed. That would make a good ending for the presentation."),
], [mcq([
    ("What surprised Priya about the survey results?", ["how many beekeepers were children", "how few beekeepers sell honey", "how expensive beekeeping is"], 1, "'how few beekeepers actually sell their honey'."),
    ("According to the survey, the most common reason for starting beekeeping is", ["to educate children", "to relax", "to help the environment"], 2, "'The top reason given was helping the environment.'"),
    ("What was the biggest problem reported by beekeepers?", ["complaints from neighbours", "a lack of nearby flowers", "the cost of equipment"], 1, "'finding enough flowers for the bees within a short distance'."),
    ("Why do some researchers think there are too many hives in cities?", ["Honeybees compete with wild bees.", "Bees are a danger to the public.", "Honey quality is falling."], 0, "Honeybees compete with wild bees for food."),
    ("What message do the students decide to give?", ["People should keep more bees.", "People should plant more flowers.", "Cities should ban beekeeping."], 1, "'plant more flowers instead'."),
  ]),
  match("Comments", [("A", "provides useful background only"), ("B", "contains the most reliable data"), ("C", "is based on too few people"),
                     ("D", "needs to be updated"), ("E", "proposes a solution"), ("F", "is too technical for the audience")], [
    ("Henderson", "A", "History of beekeeping: 'background rather than evidence'."),
    ("Malik", "B", "'the one with the strongest data'."),
    ("Okafor", "C", "'They only interviewed twelve beekeepers'."),
    ("City council guidelines", "D", "'a bit out of date'."),
    ("Lindqvist", "E", "'it suggests a solution'."),
  ], "What do the students say about each source? Choose FIVE answers from the box and write the correct letter, A–F."),
])

P4 = part(4, "The science of sleep in teenagers", "You will hear a lecture about sleep patterns in teenagers.",
  {"A": "am_michael"}, {"A": "Lecturer"}, [
  ("A", "Good morning. Today I want to look at a topic that affects almost every family with teenagers: sleep. Parents often complain that teenagers go to bed too late and won't get up in the morning, and they tend to blame laziness or late-night phone use. But research over the last thirty years shows that something more basic is happening."),
  ("A", "Every human has an internal body clock, which controls when we feel sleepy and when we feel alert. One of the key signals in this system is a hormone called melatonin, which the body releases in the evening to prepare us for sleep. In teenagers, the release of melatonin starts about two hours later than in children or adults. So a fifteen-year-old genuinely may not feel tired until around eleven at night."),
  ("A", "The problem is that school timetables haven't changed. If a teenager falls asleep at eleven and has to get up at six thirty, they get around seven and a half hours, whereas most researchers recommend between eight and ten hours at this age. Over a week, this adds up to a significant sleep debt."),
  ("A", "What are the effects? The most obvious is on concentration. Students who sleep less perform worse in tests of memory, and they find it harder to pay attention in class. But there are effects on mood too. Teenagers who regularly sleep less than seven hours are more likely to report feeling anxious, and there is evidence of a link with weight gain, because tiredness affects the hormones that control appetite."),
  ("A", "So what can be done? One option that's been tested is simply starting the school day later. In one well-known study in the United States, schools moved their start time from seven thirty to eight thirty. Students slept on average forty minutes more each night, and attendance improved, particularly in the first lesson of the day. Interestingly, the number of car accidents involving teenage drivers in the area also fell."),
  ("A", "Of course, there are objections. Parents worry about childcare and transport, and teachers point out that a later start means a later finish, which can clash with sports and part-time jobs."),
  ("A", "There are also things families can do. The light from screens, especially blue light, delays the release of melatonin even further, so experts advise switching off devices an hour before bed. Keeping a regular routine helps as well, even at weekends. Many teenagers try to catch up by sleeping until midday on Saturday and Sunday, but this actually makes it harder to fall asleep on Sunday night. Finally, exposure to natural light in the morning, for example walking to school, helps reset the body clock earlier."),
  ("A", "Next week, we'll look at sleep in older adults, where the pattern is almost the opposite."),
], [form("Teenagers and sleep", [
  ("Parents often blame laziness or late-night ______ use.", ["phone"], "'tend to blame laziness or late-night phone use'."),
  ("The hormone ______ prepares the body for sleep.", ["melatonin"], "'a hormone called melatonin'."),
  ("In teenagers, it is released about ______ hours later than in adults.", ["two", "2"], "'about two hours later'."),
  ("Recommended sleep for teenagers: between eight and ______ hours.", ["ten", "10"], "'between eight and ten hours'."),
  ("Lack of sleep reduces performance in tests of ______.", ["memory"], "'perform worse in tests of memory'."),
  ("Regular short sleep is linked to anxiety and ______ gain.", ["weight"], "'a link with weight gain'."),
  ("A later start improved ______, especially in the first lesson.", ["attendance"], "'attendance improved, particularly in the first lesson'."),
  ("Teachers say a later finish can clash with sports and part-time ______.", ["jobs"], "'clash with sports and part-time jobs'."),
  ("Screens give off ______ light, which delays sleep.", ["blue"], "'especially blue light'."),
  ("Morning exposure to ______ light helps reset the body clock.", ["natural"], "'exposure to natural light in the morning'."),
], kind="notes", words="ONE WORD ONLY")])

LISTENING = dict(title="Bike Hire, a Maritime Museum, Urban Bees and Teenage Sleep", parts=[P1, P2, P3, P4])

# ═════════════════════ READING ═════════════════════
R1 = passage("The Ice Trade", [
  ("A", "In the winter of 1806, a young Boston merchant named Frederic Tudor loaded a ship with 130 tonnes of ice cut from a frozen pond and sent it to the Caribbean island of Martinique. Friends thought the idea was absurd: how could frozen water survive a three-week voyage into the tropics? Much of the cargo did melt, and the venture lost money. Yet within thirty years, Tudor had become one of the richest men in America, and ice from New England was being shipped as far as India. His story is often told as an example of stubborn ambition, but historians point out that it is also a story about how an entirely new market can be created from a product that most people had never considered buying."),
  ("B", "Tudor's early failures taught him that the challenge was not cutting ice but keeping it. He experimented with different forms of insulation and found that sawdust, a waste product of New England's timber mills, was cheap and remarkably effective. Packed tightly around blocks of ice in the hold of a ship, it reduced losses from more than half the cargo to under a tenth. He also built ice houses at his destination ports, thick-walled stores where ice could be kept for months and sold gradually. The first ice house he built in Havana leaked badly, and he lost an entire season's supply before redesigning it with double walls filled with straw and charcoal. Each improvement was costly, and on several occasions Tudor came close to bankruptcy and was even briefly imprisoned for debt."),
  ("C", "Creating demand was just as difficult. In hot countries, few people had ever seen ice, and fewer still knew what to do with it. Tudor gave it away free to bar owners and showed them how to make cold drinks; once customers had tasted them, they were unwilling to go back to warm ones. He persuaded doctors that ice could help reduce the fevers of patients, and he sold ice-cream-making equipment to wealthy families. By the 1830s, cold drinks had become a symbol of luxury in cities from Havana to Calcutta. In Calcutta, a large ice house was built with money raised from local merchants, who were so keen to secure supplies that they offered to pay for the building themselves."),
  ("D", "The industry also depended on new technology for harvesting. In the early years, ice was cut by hand with axes and saws, which was slow and produced irregular blocks that were difficult to pack. In 1825, Nathaniel Wyeth, one of Tudor's suppliers, introduced a horse-drawn cutter that scored the surface of a frozen lake in a grid pattern. Workers could then break off uniform blocks, which stacked neatly and lost less ice through gaps. This single invention halved the cost of harvesting. Other tools soon followed, including ice ploughs, long saws and steam-powered elevators that lifted blocks into storage buildings beside the lakes, some of which could hold more than twenty thousand tonnes."),
  ("E", "By the mid-nineteenth century, the natural ice trade was employing tens of thousands of people. Every winter, farmers and labourers left their usual work to harvest ice on lakes across New England, and later in Norway, which became Europe's leading exporter. In cities, ice was delivered to homes by horse and cart, where it was kept in wooden 'iceboxes', the ancestors of the modern refrigerator. For the first time, ordinary families could store meat, milk and vegetables for several days. Brewers, butchers and fishermen were among the biggest customers, since ice allowed them to keep their goods fresh for longer and to sell them further from where they were produced."),
  ("F", "Ironically, the success of natural ice helped to create the technology that would destroy it. As people came to depend on cold storage, the industry became vulnerable to warm winters, when lakes did not freeze thickly enough to harvest. Shortages in the 1880s pushed prices up sharply and encouraged investment in mechanical refrigeration, which used chemicals and compressors to produce ice artificially. Pollution was another factor: as cities grew, the lakes near them became dirty, and doctors began to warn that natural ice could carry disease. Public health campaigns in several American cities encouraged families to buy only manufactured ice, and many ice companies began to advertise the fact that their product had never been near a lake."),
  ("G", "By the 1920s, electric refrigerators were appearing in middle-class homes, and the natural ice trade had all but disappeared. Its influence, however, remained. The habits it created, from cold drinks to the expectation that food could be kept fresh, became part of everyday life, and the infrastructure of cold storage it pioneered laid the foundations for the global food supply chains we rely on today."),
], [
  headings(["A practical solution to waste", "How a product became fashionable", "An unlikely beginning", "Reducing the cost of collection",
            "Changes in daily life", "The government takes control", "Problems that led to decline", "A lasting legacy"], [
    ("B", "i", "Paragraph B: sawdust (a waste product) and ice houses solved the problem of keeping ice."),
    ("C", "ii", "Paragraph C: Tudor created demand until cold drinks became a symbol of luxury."),
    ("D", "iv", "Paragraph D: Wyeth's cutter 'halved the cost of harvesting'."),
    ("E", "v", "Paragraph E: iceboxes let ordinary families store food for days."),
    ("F", "vii", "Paragraph F: warm winters, shortages and pollution."),
    ("G", "viii", "Paragraph G: its influence 'remained'."),
  ]),
  tfng([
    ("Tudor's first shipment of ice was profitable.", "FALSE", "Paragraph A: 'the venture lost money'."),
    ("Sawdust was more expensive than other insulating materials.", "FALSE", "Paragraph B: sawdust was 'cheap and remarkably effective'."),
    ("Tudor offered ice to bar owners without charge.", "TRUE", "Paragraph C: 'Tudor gave it away free to bar owners'."),
    ("Wyeth was employed directly by Tudor's company.", "NOT GIVEN", "Paragraph D only says Wyeth was 'one of Tudor's suppliers'."),
  ]),
  complete([
    ("Norway became the leading ______ of ice in Europe.", ["exporter"], "Paragraph E: 'Norway, which became Europe's leading exporter'."),
    ("Ice was kept in homes in wooden containers called ______.", ["iceboxes"], "Paragraph E: wooden 'iceboxes'."),
    ("Warm ______ meant lakes did not freeze enough to be harvested.", ["winters"], "Paragraph F: 'vulnerable to warm winters'."),
  ], words="ONE WORD ONLY"),
])

R2 = passage("Why We Remember Stories", [
  ("A", "Psychologists have long known that people remember information better when it is presented as a story. In a classic experiment, two groups of students were asked to learn the same list of twelve unrelated nouns. One group simply repeated the words; the other was told to link them together in a short narrative. When tested later, the storytellers recalled on average six to seven times as many words. The effect has been reproduced many times, and it holds for children and adults alike."),
  ("B", "Why should stories be so memorable? One explanation focuses on structure. A story creates a chain of cause and effect: one event leads to another, so remembering one part helps us to retrieve the next. In this sense, a story works rather like a rope, in which each strand is supported by the others. Lists, by contrast, offer no such links, and each item must be stored separately. Researchers at the University of Toronto found that when the logical order of a story was disrupted, for example by placing the events in random order, recall fell almost to the level of an unconnected list. The same researchers found that stories with a clear goal for the main character were remembered better than stories in which events simply happened one after another, suggesting that purpose, not just sequence, is what holds a narrative together."),
  ("C", "A second explanation emphasises emotion. Stories typically involve characters with goals, obstacles and outcomes, and we respond to these with feelings such as curiosity, anxiety or relief. Emotional arousal is known to strengthen the formation of memories, partly through the action of a small brain structure called the amygdala, which signals that an experience is important. This may be why we remember the plot of a film seen years ago but not the content of a lecture heard last week. Neuroscientists have also observed that when people listen to a story, activity in their brains tends to become synchronised with that of the storyteller, something that does not happen when they hear a list of facts."),
  ("D", "A third view, associated with the psychologist Jerome Bruner, suggests that narrative is not just a convenient way of packaging information but a fundamental mode of human thinking. Bruner distinguished between 'paradigmatic' thought, which deals with general laws and categories, and 'narrative' thought, which deals with particular people and events. In his view, the two are equally important, but narrative thinking develops earlier in children and is used far more in everyday life. When we explain our own behaviour, justify a decision or try to understand the actions of others, we almost always do so by telling a story about intentions, causes and consequences."),
  ("E", "These findings have obvious implications for education. Some teachers now present scientific discoveries as stories, describing the people involved, the problems they faced and the mistakes they made along the way, rather than simply stating the results. Early studies suggest that students taught this way not only remember more but also show greater interest in the subject. However, critics warn that stories can distort the truth: the need for a satisfying plot may lead teachers to exaggerate the role of individual geniuses and ignore the slow, collective nature of most scientific work. A frequently cited example is the discovery of penicillin, which is usually told as the story of one scientist noticing mould on a dish, although turning that observation into a useful medicine took a large team more than a decade."),
  ("F", "Stories may also be used to mislead. Because a coherent narrative feels convincing, people tend to judge it as more likely to be true than a set of isolated facts, even when the facts are better supported by evidence. The psychologists Amos Tversky and Daniel Kahneman showed that adding plausible details to a scenario made people rate it as more probable, although logically each extra detail can only make it less likely. Advertisers and politicians, it seems, have understood this for a long time."),
  ("G", "None of this means that stories should be avoided; rather, it suggests that we should be aware of their power. As one researcher put it, a story is a tool, and like any tool its value depends on how it is used. The challenge for teachers, journalists and scientists alike is to harness the memorability of narrative without sacrificing accuracy."),
], [
  matchinfo("ABCDEFG", [
    ("an example of how stories can make people misjudge probability", "F", "Paragraph F: Tversky and Kahneman's plausible details."),
    ("a reference to a part of the brain", "C", "Paragraph C: the amygdala."),
    ("a comparison of two types of thinking", "D", "Paragraph D: paradigmatic versus narrative thought."),
    ("evidence that the order of events affects memory", "B", "Paragraph B: disrupted order reduced recall."),
    ("a warning about simplifying the history of science", "E", "Paragraph E: exaggerating individual geniuses."),
  ]),
  features("List of People", [("A", "Jerome Bruner"), ("B", "Amos Tversky and Daniel Kahneman"), ("C", "researchers at the University of Toronto")], [
    ("Narrative thinking appears before other kinds of thinking in childhood.", "A", "Paragraph D: narrative thinking 'develops earlier in children'."),
    ("Extra details can make a situation seem more likely.", "B", "Paragraph F."),
    ("Mixing up the sequence of a story makes it harder to recall.", "C", "Paragraph B."),
  ], "Match each statement with the correct person or people, A, B or C."),
  rmcq([
    ("In the classic experiment in paragraph A, the students who made up a story", ["learned the words more quickly", "remembered far more of the words", "chose different words to learn", "were all children"], 1, "They 'recalled on average six to seven times as many words'."),
    ("According to paragraph C, we remember films because", ["they are repeated many times", "they contain visual images", "they produce emotional responses", "we watch them with other people"], 2, "Emotional arousal strengthens memory."),
    ("What does the writer conclude in the final paragraph?", ["Stories should not be used in schools.", "Stories are useful if used carefully.", "Facts are always more reliable than stories.", "Most stories are designed to mislead."], 1, "'a story is a tool' — we should be aware of its power."),
  ]),
  complete([
    ("Students taught science through stories showed more ______ in the subject.", ["interest"], "Paragraph E: 'greater interest in the subject'."),
    ("Critics say the need for a good ______ can lead to exaggeration.", ["plot"], "Paragraph E: 'the need for a satisfying plot'."),
  ], words="ONE WORD ONLY", what="summary"),
])

R3 = passage("The Economics of Free", [
  ("A", "For most of history, if something was free it was probably worth little. Today, some of the most valuable companies in the world give away their main products. Search engines, email services, maps and social networks charge their users nothing, yet together they are worth trillions of dollars. At the same time, many people feel that free online services have made their lives better in ways that are hard to measure, since economic statistics such as national income only record activities for which someone pays. Understanding how this is possible requires us to think carefully about what 'free' actually means."),
  ("B", "The simplest model is cross-subsidy: one product is given away to sell another. Razor manufacturers have long sold handles cheaply and made their profits on replacement blades, and printer companies follow the same strategy with ink. In the digital economy, the most common version is advertising. Users receive a service at no charge, and the company sells their attention, and increasingly data about their behaviour, to advertisers. In this model, as the familiar saying goes, if you are not paying for the product, you are the product. The model is not new: commercial radio and television have been funded by advertising for almost a century. What is different today is the precision with which advertisements can be targeted at individual users."),
  ("C", "A second model, often called 'freemium', relies on a small proportion of users paying for premium features. Music streaming services, language-learning apps and online storage providers typically offer a basic version free of charge and a more advanced version for a monthly fee. The economics work because the cost of serving one additional user of digital software is close to zero. If one user in twenty pays, the company may cover the costs of all the others. Critics argue, however, that freemium products are sometimes designed to be deliberately frustrating, so that users feel pressure to upgrade. Video games are a particularly controversial example, since some free games encourage players, including children, to make repeated small purchases in order to progress more quickly."),
  ("D", "The power of the word 'free' goes beyond simple arithmetic. In a series of experiments, the behavioural economist Dan Ariely offered people a choice between a high-quality chocolate for fifteen cents and an ordinary one for one cent. Most chose the better chocolate. But when both prices were reduced by one cent, so that the ordinary chocolate became free, the majority switched to it, even though the difference in price had not changed. Ariely argued that 'free' is not just another price but an emotional trigger that makes us forget about the costs and risks involved."),
  ("E", "Those hidden costs can be considerable. Free services may collect large amounts of personal information, and users rarely read the terms and conditions that explain how it will be used. There are also costs in time and attention: services funded by advertising have a strong incentive to keep users engaged for as long as possible, which some researchers link to problems with concentration and sleep. Features such as endless scrolling and automatic playing of the next video were designed specifically to reduce the moments at which a user might decide to stop. Economists describe this as a shift from paying with money to paying with attention."),
  ("F", "Free products also affect competition. When a large company offers a service at no charge, smaller rivals that need to charge for similar products may find it impossible to survive. Some economists believe that traditional competition law, which focuses on whether consumers pay too much, is poorly suited to markets where the price is zero. They propose that regulators should also consider other measures of harm, such as reduced privacy or lower quality."),
  ("G", "Not everything free is commercial, of course. Online encyclopedias, open-source software and many educational resources are produced by volunteers or funded by donations, and their creators do not seek profit at all. Their existence shows that motivations such as reputation, learning and the satisfaction of contributing to a shared project can be powerful enough to sustain large-scale production. Whether these models can survive alongside commercial giants remains an open question."),
], [
  tfng([
    ("Search engines and social networks are among the world's most valuable businesses.", "YES", "Paragraph A: 'together they are worth trillions of dollars'."),
    ("Advertising is the least common way of funding free digital services.", "NO", "Paragraph B: 'the most common version is advertising'."),
    ("Freemium companies need most of their users to pay.", "NO", "Paragraph C: 'If one user in twenty pays...'"),
    ("Some freemium products may be made inconvenient on purpose.", "YES", "Paragraph C: 'designed to be deliberately frustrating'."),
    ("Most users carefully read the terms and conditions of free services.", "NO", "Paragraph E: 'users rarely read the terms and conditions'."),
    ("Volunteer-made resources are generally of lower quality than commercial ones.", "NOT GIVEN", "Paragraph G does not compare quality."),
  ], yn=True),
  rmcq([
    ("The examples of razors and printers are used to illustrate", ["a business that failed", "the cross-subsidy model", "the freemium model", "products that are always free"], 1, "Paragraph B: cross-subsidy."),
    ("In Ariely's experiment, when the ordinary chocolate became free,", ["people bought both chocolates", "people chose it more often", "the price difference increased", "people stopped buying chocolate"], 1, "'the majority switched to it'."),
    ("Some economists believe competition law should", ["ban free products", "consider harms other than price", "protect large companies", "focus only on what consumers pay"], 1, "Paragraph F: 'consider other measures of harm'."),
    ("What is the purpose of paragraph G?", ["to show that free products are always commercial", "to describe free products not made for profit", "to criticise volunteers", "to predict the end of commercial giants"], 1, "Online encyclopedias, open source — 'do not seek profit'."),
  ]),
  complete([
    ("Digital companies can give products away because serving one extra user costs almost ______.", ["nothing", "zero"], "Paragraph C: 'close to zero'."),
    ("Ariely described 'free' as an emotional ______.", ["trigger"], "Paragraph D: 'an emotional trigger'."),
    ("Economists say users now pay with their ______ rather than money.", ["attention"], "Paragraph E: 'paying with attention'."),
    ("Small companies that must ______ may not survive against free rivals.", ["charge"], "Paragraph F: 'rivals that need to charge'."),
  ], words="ONE WORD ONLY", what="summary"),
], subtitle="How companies make money by giving things away")

READING = dict(title="The Ice Trade · Why We Remember Stories · The Economics of Free", passages=[R1, R2, R3])

# ═════════════════════ WRITING ═════════════════════
WRITING = dict(title="Commuting Methods and Working From Home",
  t1={"prompt": "The bar chart below shows the percentage of workers using different methods to travel to work in one city in 2004 and 2024.\n\nSummarise the information by selecting and reporting the main features, and make comparisons where relevant.\n\nWrite at least 150 words.",
      "chart": {"type": "bar", "title": "How workers travel to work (%)", "unit": "%", "categories": ["Car", "Bus", "Metro", "Bicycle", "Walking"],
                "series": [{"name": "2004", "values": [52, 21, 9, 4, 14]}, {"name": "2024", "values": [38, 18, 22, 11, 11]}]}},
  t2={"prompt": "Since the pandemic, many companies have allowed their employees to work from home for some or all of the week. Some people believe this is good for both workers and employers, while others think it has serious disadvantages.\n\nDiscuss both these views and give your own opinion.\n\nGive reasons for your answer and include any relevant examples from your own knowledge or experience.\n\nWrite at least 250 words."})

# ═════════════════════ SPEAKING ═════════════════════
SPEAKING = dict(title="Neighbours and Community",
  p1={"topic": "your neighbourhood", "qs": ["Can you describe the area where you live?", "How long have you lived there?",
       "Do you know your neighbours well?", "What would you change about your neighbourhood if you could?"]},
  p2={"card": "Describe a time when you helped someone in your community.",
      "bullets": ["who you helped", "what the situation was", "what you did"], "explain": "and explain how you felt about helping this person."},
  p3={"topic": "community and volunteering", "qs": ["Why do you think some people volunteer and others don't?",
       "Is community life stronger in villages or in cities? Why?", "How has technology changed the way neighbours communicate?",
       "Should schools require students to do community service?"]})

MOCK = mock(1, LISTENING, READING, WRITING, SPEAKING)
