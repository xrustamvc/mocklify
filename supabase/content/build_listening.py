"""IELTS Listening testlari: skript (audio uchun) + savollar. Mocklify uchun original yozilgan.
python3 build_listening.py [n ...]  -> listening_import.sql uchun SQL qatorlari
Har bir test: Part 1 (dialog, forma to'ldirish, 7 savol) + Part 2 (monolog, A/B/C, 6 savol).
Audio fayllar: apps/web/public/audio/listening/{n}-1.mp3, {n}-2.mp3 (make_audio.py yaratadi)."""
import json, sys

# Kokoro ovozlari: bf_/bm_ = britancha ayol/erkak, af_/am_ = amerikancha
TESTS = []

def T(**kw):
    TESTS.append(kw)

# ───────────────────────── Test 2 ─────────────────────────
T(n=2, title="Joining a Sports Centre",
  p1=dict(title="Sports centre membership", context="You will hear a man phoning a sports centre to ask about membership.",
    voices={"A": "bf_emma", "B": "bm_george"}, names={"A": "Receptionist", "B": "Caller"},
    lines=[
      ("A", "Good morning, Riverside Sports Centre. How can I help you?"),
      ("B", "Hello. I'd like to join the centre, and I was hoping you could tell me about the different types of membership."),
      ("A", "Of course. We have three options. There's standard membership, which gives you the gym and the pool. Then there's off-peak membership, which is the same, but you can only come before four in the afternoon. And finally, family membership."),
      ("B", "I work in the daytime, so I think standard would suit me best. How much is that?"),
      ("A", "It's forty-two pounds a month. It used to be thirty-eight, but the price went up in January."),
      ("B", "That's fine. Can I sign up over the phone?"),
      ("A", "Yes, I can take your details now. Could I have your full name, please?"),
      ("B", "It's Daniel Harlow."),
      ("A", "Is that H, A, R, L, O, W?"),
      ("B", "That's right."),
      ("A", "And your address?"),
      ("B", "Fourteen Mill Lane, in Westbury."),
      ("A", "Thank you. And what's the best phone number to contact you on?"),
      ("B", "My mobile is oh seven seven three, double four, nine, two, six, one."),
      ("A", "Lovely. Now, all new members have to attend a short induction session before using the gym. It's about an hour, and one of our trainers shows you how to use the equipment safely."),
      ("B", "When are those?"),
      ("A", "We run them on Tuesday and Thursday evenings. Thursday is quite full this month, so I'd suggest Tuesday."),
      ("B", "Tuesday is good for me."),
      ("A", "Great. And when you come, please bring a towel and a padlock for the lockers. We do sell padlocks at reception, but most people prefer to bring their own."),
      ("B", "Is there parking at the centre?"),
      ("A", "Yes, there's a car park behind the building. It's free for members, but you need to show your membership card at the barrier."),
      ("B", "Perfect. Thanks very much for your help."),
    ],
    form="Riverside Sports Centre: new member form",
    qs=[
      ("Type of membership: ______", ["standard"], "He says standard 'would suit me best'."),
      ("Monthly cost: £______", ["42", "forty-two", "£42"], "It is forty-two pounds a month; thirty-eight was the old price."),
      ("Surname: ______", ["harlow"], "The receptionist spells it: H-A-R-L-O-W."),
      ("Address: 14 ______ Lane, Westbury", ["mill"], "'Fourteen Mill Lane, in Westbury.'"),
      ("Induction session day: ______", ["tuesday"], "Thursday is full, so they choose Tuesday."),
      ("Bring a towel and a ______", ["padlock", "lock"], "'please bring a towel and a padlock'."),
      ("Car park: free, but show your ______ at the barrier", ["membership card", "card"], "'you need to show your membership card at the barrier'."),
    ]),
  p2=dict(title="A guided visit to the city museum", context="You will hear a guide talking to a group of visitors at the start of a museum tour.",
    voices={"A": "bm_lewis"}, names={"A": "Guide"},
    lines=[
      ("A", "Good morning, everyone, and welcome to the Harbour City Museum. My name is Tom, and I'll be your guide for the next ninety minutes. Before we start, I'd like to give you a few practical details."),
      ("A", "First of all, the museum is much bigger than it looks from the outside. It was originally a warehouse for the old port, and it was turned into a museum about thirty years ago. Most visitors are surprised to learn that it covers four floors, including the basement."),
      ("A", "We'll begin on the ground floor with the history of the harbour. Many people expect the ships to be the highlight, but in my experience it's the collection of letters written by sailors to their families that visitors talk about most. They give a very personal picture of life at sea."),
      ("A", "After that, we'll take the lift to the second floor. The first floor is closed this week while new lighting is being installed, so unfortunately we won't be able to see the textile exhibition. It should reopen next month."),
      ("A", "On the second floor you'll find the photography gallery. Please note that you're welcome to take photos anywhere in the museum, but not with a flash, because strong light damages the older pictures."),
      ("A", "We'll finish the tour in the basement, where there's an interactive area. It was designed mainly for school groups, but adults usually enjoy it just as much. You can try loading cargo onto a model ship, which is harder than it sounds."),
      ("A", "If you need a break during the tour, the café is on the ground floor next to the shop. It's a little expensive, I'm afraid, but the cakes are made locally. Members of the museum get ten per cent off in both the café and the shop."),
      ("A", "Finally, if you'd like to come back, your ticket is valid for the rest of today, so you can leave and return as many times as you like before closing time, which is five thirty. Right, if you'd like to follow me, we'll start with the harbour gallery."),
    ],
    qs=[
      ("What surprises most visitors about the museum building?", ["its age", "its size", "its location"], 1, "The guide says visitors are surprised it covers four floors: it is bigger than it looks."),
      ("According to the guide, which part of the harbour collection do visitors talk about most?", ["the model ships", "the sailors' letters", "the old maps"], 1, "'it's the collection of letters written by sailors ... that visitors talk about most'."),
      ("Why is the first floor closed this week?", ["New lighting is being installed.", "A textile exhibition is being prepared.", "The lift is being repaired."], 0, "'closed this week while new lighting is being installed'."),
      ("What does the guide say about taking photographs?", ["It is not allowed in the photography gallery.", "It is allowed everywhere without a flash.", "Visitors must pay for a photo permit."], 1, "Photos are welcome anywhere, but not with a flash."),
      ("The interactive area in the basement", ["is only open to school groups.", "is popular with adults too.", "is closed in the afternoon."], 1, "'adults usually enjoy it just as much'."),
      ("What can visitors do with their ticket today?", ["get a discount in the café", "join a second guided tour", "leave and come back before closing"], 2, "The ticket lets them leave and return as many times as they like before 5.30. The discount is only for members."),
    ]))

# ───────────────────────── Test 6 ─────────────────────────
T(n=6, title="Renting a Flat",
  p1=dict(title="Flat enquiry", context="You will hear a student phoning a letting agency about a flat.",
    voices={"A": "bm_george", "B": "bf_isabella"}, names={"A": "Agent", "B": "Student"},
    lines=[
      ("A", "Parkside Lettings, Mark speaking."),
      ("B", "Hi, I'm calling about the flat advertised on your website. The one on Queen Street."),
      ("A", "Ah yes, the two-bedroom flat. It's still available. Are you looking for yourself?"),
      ("B", "For me and a friend. We're both students at the university. Could you tell me a bit more about it?"),
      ("A", "Sure. It's on the third floor of a modern building. There's no lift, I'm afraid, but the stairs are quite wide. The rent is seven hundred and fifty pounds a month."),
      ("B", "Does that include bills?"),
      ("A", "It includes water, but not electricity or internet. Most tenants in that building pay around sixty pounds a month for electricity."),
      ("B", "And is it furnished?"),
      ("A", "Partly. The bedrooms have beds and wardrobes, and the kitchen has a fridge and a cooker, but there's no washing machine. There is a laundry room in the basement that all the residents share."),
      ("B", "OK. How far is it from the university?"),
      ("A", "It's about a twenty-minute walk, or five minutes by bike. There's a bike store at the back of the building, which is useful."),
      ("B", "That sounds good. When would we be able to see it?"),
      ("A", "I can show you round on Friday afternoon, or Saturday morning if that's easier."),
      ("B", "Saturday would be better, because we both have lectures on Friday."),
      ("A", "Fine. Shall we say ten thirty on Saturday? Could I take your name?"),
      ("B", "Yes, it's Sophie Kerr. That's K, E, double R."),
      ("A", "Thanks, Sophie. And one more thing: if you decide to take it, we ask for a deposit of one month's rent, and we'll also need a reference from a previous landlord or from your university."),
      ("B", "That shouldn't be a problem. I'll ask my department for one."),
      ("A", "Perfect. See you on Saturday, then. The building has a blue door. You can't miss it."),
    ],
    form="Parkside Lettings: viewing notes",
    qs=[
      ("Address: ______ Street", ["queen"], "'The one on Queen Street.'"),
      ("Floor: ______", ["third", "3rd", "3"], "'It's on the third floor'."),
      ("Rent per month: £______", ["750", "seven hundred and fifty", "£750"], "'seven hundred and fifty pounds a month'."),
      ("Rent includes: ______ only", ["water"], "'It includes water, but not electricity or internet.'"),
      ("Not provided: a ______", ["washing machine"], "'there's no washing machine'."),
      ("Viewing day: ______ at 10.30", ["saturday"], "Friday is not possible because of lectures, so Saturday."),
      ("Needed: deposit and a ______", ["reference"], "'we'll also need a reference'."),
    ]),
  p2=dict(title="A community garden project", context="You will hear a radio presenter interviewing the organiser of a community garden.",
    voices={"A": "af_heart", "B": "am_michael"}, names={"A": "Presenter", "B": "Organiser"},
    lines=[
      ("A", "This morning I'm joined by Greg Patel, who started the Elm Road Community Garden three years ago. Greg, how did it all begin?"),
      ("B", "Well, there was an empty piece of land behind the library that had been unused for years. People were throwing rubbish there. A few of us thought it could be put to better use, so we asked the council if we could turn it into a garden."),
      ("A", "Was that difficult?"),
      ("B", "Surprisingly not. The council agreed quite quickly. The hard part was actually the soil. It was in very poor condition, so for the first year we grew vegetables in raised wooden boxes filled with new soil."),
      ("A", "And who looks after the garden now?"),
      ("B", "We have about forty regular volunteers. Some are retired, but a lot of them are young families. We also work with the primary school next door. Each class has its own small area, and the children are responsible for it."),
      ("A", "What happens to the food you grow?"),
      ("B", "Volunteers can take some home, of course, but most of it goes to the local food bank. Last year we gave them over five hundred kilos of vegetables."),
      ("A", "That's impressive. Are there other benefits?"),
      ("B", "Definitely. For me, the biggest one has been social. People who had lived on the same street for years without speaking now meet every weekend. Several older residents have told us the garden stopped them from feeling lonely."),
      ("A", "What are your plans for the future?"),
      ("B", "We've just been given money to build a small greenhouse, so we'll be able to grow things through the winter. And we'd like to start cooking classes, using what we grow, but we're still looking for a suitable kitchen."),
      ("A", "And if listeners want to get involved?"),
      ("B", "Just come along. We're there every Saturday from nine until twelve. You don't need any experience, and we provide all the tools."),
    ],
    qs=[
      ("What was the land used for before the garden?", ["It was a car park.", "It was empty and full of rubbish.", "It belonged to the library."], 1, "It had been unused for years and people threw rubbish there. It was only behind the library."),
      ("What was the main problem at the beginning?", ["getting permission from the council", "the poor quality of the soil", "finding enough volunteers"], 1, "The council agreed quickly; 'The hard part was actually the soil.'"),
      ("Most of the vegetables grown in the garden", ["are sold at a market.", "are given to a food bank.", "are used by the school."], 1, "'most of it goes to the local food bank'."),
      ("According to Greg, the biggest benefit of the garden has been", ["meeting neighbours.", "eating healthier food.", "teaching children."], 0, "'the biggest one has been social'; neighbours now meet every weekend."),
      ("What will the new money be spent on?", ["a kitchen", "a greenhouse", "new tools"], 1, "'We've just been given money to build a small greenhouse'."),
      ("New volunteers need to", ["bring their own tools.", "have some gardening experience.", "come on a Saturday morning."], 2, "They meet every Saturday 9–12; no experience needed and tools are provided."),
    ]))

# ───────────────────────── Test 10 ─────────────────────────
T(n=10, title="Booking a Cooking Course",
  p1=dict(title="Cooking course booking", context="You will hear a woman phoning a cookery school to book a course.",
    voices={"A": "am_adam", "B": "af_bella"}, names={"A": "Assistant", "B": "Caller"},
    lines=[
      ("A", "Good afternoon, Green Table Cookery School."),
      ("B", "Hello. I saw your leaflet and I'm interested in one of your evening courses."),
      ("A", "Great. Which one were you thinking of?"),
      ("B", "I'm not sure yet. I'm a complete beginner, really."),
      ("A", "Then I'd recommend our Basics course. It covers simple things like soups, bread and pasta. The Italian course is very popular, but it's really for people who already have some experience."),
      ("B", "Basics sounds right. How long does it last?"),
      ("A", "It's six weeks, one evening a week. Classes start at seven and finish at nine thirty."),
      ("B", "And which evening is it?"),
      ("A", "This term it's on Wednesdays. It was on Mondays last term, but we changed it because of the room."),
      ("B", "Wednesday is fine. What's the cost?"),
      ("A", "The full course is one hundred and twenty pounds. That includes all the ingredients, and you take home whatever you cook."),
      ("B", "Do I need to bring anything?"),
      ("A", "Just an apron. We provide knives and all the other equipment. Oh, and some containers to carry your food home in."),
      ("B", "OK. Can I book now?"),
      ("A", "Of course. Can I take your name?"),
      ("B", "Ruth Langley."),
      ("A", "And an email address, so I can send you a confirmation?"),
      ("B", "It's ruth dot langley at mailbox dot com."),
      ("A", "Thank you. And do you have any allergies or foods you don't eat? We like to know in advance."),
      ("B", "Yes, I'm allergic to nuts."),
      ("A", "No problem, I'll make a note of that. The course starts on the twelfth of March, and the school is on the second floor, above the bakery on Station Road."),
      ("B", "Wonderful. Thank you."),
    ],
    form="Green Table Cookery School: booking",
    qs=[
      ("Course: ______", ["basics"], "The beginner course is called Basics; the Italian course is for people with experience."),
      ("Length: ______ weeks", ["6", "six"], "'It's six weeks, one evening a week.'"),
      ("Day: ______", ["wednesday", "wednesdays"], "'This term it's on Wednesdays.' Monday was last term."),
      ("Cost: £______ (includes ingredients)", ["120", "one hundred and twenty", "£120"], "'one hundred and twenty pounds'."),
      ("Bring: an apron and some ______", ["containers"], "'some containers to carry your food home in'."),
      ("Allergy: ______", ["nuts", "nut"], "'I'm allergic to nuts.'"),
      ("Start date: ______ March", ["12", "12th", "twelfth"], "'The course starts on the twelfth of March'."),
    ]),
  p2=dict(title="Welcome to the city library", context="You will hear a librarian talking to new members about the library's services.",
    voices={"A": "bf_emma"}, names={"A": "Librarian"},
    lines=[
      ("A", "Hello, everyone, and thank you for joining us for this short introduction to the Central Library. I'll explain how things work here, and then you're free to explore on your own."),
      ("A", "First, borrowing. With your new card you can take out up to twelve items at a time. Books can be kept for three weeks, while DVDs and magazines must be returned after one week. You can renew items online, as long as nobody else has reserved them."),
      ("A", "We no longer charge fines for late returns of children's books, but adult items still have a small daily charge. We find most people bring things back on time anyway."),
      ("A", "Now, a few words about the building. The ground floor has new books, newspapers and the children's section. The first floor is our quiet study area. Phones must be switched to silent there, and please don't eat at the desks. If you need to work in a group, there are meeting rooms on the second floor, which you can book at the information desk."),
      ("A", "Many people don't realise that the library offers much more than books. We have free computer classes every Tuesday morning for anyone who wants to improve their digital skills. They've been especially popular with older members. And on the last Friday of every month there's an author talk in the evening. These are free, but places are limited, so you'll need a ticket from the front desk."),
      ("A", "Our wifi is free for all members. You'll find the password on the back of your library card, so there's no need to ask staff for it."),
      ("A", "Finally, we're always looking for feedback. There's a suggestions box by the main entrance, and last year a suggestion from a member led to us opening on Sunday afternoons. So please do tell us what you think. Right, any questions before you go?"),
    ],
    qs=[
      ("How long can DVDs be borrowed for?", ["one week", "two weeks", "three weeks"], 0, "'DVDs and magazines must be returned after one week.' Books are three weeks."),
      ("What does the librarian say about fines?", ["There are no fines for any items.", "Children's books have no fines.", "Fines have recently increased."], 1, "No fines for children's books; adult items still have a charge."),
      ("Where can members work in a group?", ["on the ground floor", "on the first floor", "on the second floor"], 2, "Meeting rooms for groups are on the second floor; the first floor is quiet."),
      ("The computer classes", ["are held on Tuesday mornings.", "cost a small fee.", "are only for older members."], 0, "Free classes every Tuesday morning; popular with older members but open to anyone."),
      ("To attend an author talk, members must", ["book online.", "get a ticket at the front desk.", "pay at the door."], 1, "'you'll need a ticket from the front desk'."),
      ("Where can members find the wifi password?", ["at the information desk", "on their library card", "by the main entrance"], 1, "'You'll find the password on the back of your library card'."),
    ]))

# ───────────────────────── Test 14 ─────────────────────────
T(n=14, title="Reporting Lost Luggage",
  p1=dict(title="Lost luggage report", context="You will hear a passenger reporting a missing suitcase at an airport.",
    voices={"A": "bf_isabella", "B": "am_michael"}, names={"A": "Airport staff", "B": "Passenger"},
    lines=[
      ("A", "Hello, this is the baggage service desk. How can I help?"),
      ("B", "Hi. I've just arrived, and my suitcase didn't come out on the belt. I waited until everything had gone."),
      ("A", "I'm sorry to hear that. Let's fill in a report. Which flight were you on?"),
      ("B", "The flight from Madrid. Flight number IB three eight one."),
      ("A", "Three eight one. Thank you. Can you describe the suitcase?"),
      ("B", "It's a large one, dark green, with four wheels. It's quite new."),
      ("A", "Is there anything that would help us recognise it? A label, a ribbon, anything like that?"),
      ("B", "Yes, there's a yellow strap around the middle. My wife put it on so we could find it easily. That didn't work, obviously."),
      ("A", "It often helps, actually. And what's inside, roughly?"),
      ("B", "Mostly clothes. And a camera, which I'm a bit worried about."),
      ("A", "I'll note that down. Now, where are you staying? If we find it, we'll deliver it to you."),
      ("B", "I'm at the Grand Hotel, on Bridge Street, for five nights."),
      ("A", "And a contact number?"),
      ("B", "My mobile: oh seven nine one two, five five, eight, three, oh, four."),
      ("A", "Lovely. Most bags are found within forty-eight hours, often on the next flight from the same airport. In the meantime, you can buy essential items like toiletries and keep the receipts. The airline will usually pay you back up to a hundred pounds."),
      ("B", "That's useful to know."),
      ("A", "Here's your reference number. Please keep it safe. It's L, G, W, four, seven, two. You can use it to check progress on our website."),
      ("B", "Thank you very much."),
    ],
    form="Baggage report",
    qs=[
      ("Flying from: ______", ["madrid"], "'The flight from Madrid.'"),
      ("Suitcase colour: dark ______", ["green"], "'dark green, with four wheels'."),
      ("Special feature: a yellow ______", ["strap"], "'there's a yellow strap around the middle'."),
      ("Valuable item inside: a ______", ["camera"], "'And a camera, which I'm a bit worried about.'"),
      ("Hotel: Grand Hotel, ______ Street", ["bridge"], "'the Grand Hotel, on Bridge Street'."),
      ("Airline pays for essential items up to £______", ["100", "a hundred", "one hundred", "£100"], "'up to a hundred pounds'."),
      ("Reference number: LGW______", ["472"], "'L, G, W, four, seven, two'."),
    ]),
  p2=dict(title="The Lakeside Cycling Festival", context="You will hear an organiser talking about a local cycling festival.",
    voices={"A": "am_adam"}, names={"A": "Organiser"},
    lines=[
      ("A", "Thanks for having me. I'm here to tell you about this year's Lakeside Cycling Festival, which takes place on the first weekend of June. It's the festival's tenth year, and we've made a few changes."),
      ("A", "The biggest change is the location of the start. In previous years, all the rides began in the town centre, which caused a lot of traffic problems. This year everything will start and finish at Lakeside Park, where there's much more space."),
      ("A", "There are three routes. The family ride is ten kilometres and completely flat, so it's ideal for young children. The forty-kilometre route goes around the lake and has a few hills. And for experienced riders, there's the hundred-kilometre challenge, which goes up into the mountains. Last year that route was the most popular, and it filled up within a week, so if you're interested, register soon."),
      ("A", "Registration is online, and the fee depends on the route. Children under twelve ride for free on the family route, but they must be with an adult."),
      ("A", "Safety is our top priority. Helmets are compulsory on all routes, with no exceptions. There will be repair stations every ten kilometres, staffed by volunteers from local bike shops, and first-aid teams along the way."),
      ("A", "If you don't have a bike, don't worry. We've partnered with a rental company that will have bikes available at the park, including electric bikes. You'll need to reserve these in advance, though."),
      ("A", "After the rides, there'll be food stalls and live music in the park until eight in the evening. And this year, for the first time, all the money raised will go to a charity that provides bikes for children in rural schools. Last year we raised around fifteen thousand pounds, and we're hoping to beat that."),
    ],
    qs=[
      ("What is the biggest change this year?", ["the date of the festival", "the place where the rides start", "the number of routes"], 1, "Rides will start and finish at Lakeside Park instead of the town centre."),
      ("Which route was the most popular last year?", ["the family ride", "the 40-kilometre route", "the 100-kilometre challenge"], 2, "'Last year that route was the most popular' (the hundred-kilometre challenge)."),
      ("Children under twelve", ["can ride alone on the family route.", "do not pay on the family route.", "cannot take part."], 1, "They ride for free on the family route, but must be with an adult."),
      ("What does the speaker say about helmets?", ["They can be borrowed at the park.", "They are required on every route.", "They are only needed on the mountain route."], 1, "'Helmets are compulsory on all routes, with no exceptions.'"),
      ("Rental bikes", ["must be booked in advance.", "are free for festival riders.", "do not include electric bikes."], 0, "'You'll need to reserve these in advance'."),
      ("What is new about the money raised this year?", ["It will be given to a charity.", "It will pay for a new park.", "It will be more than £15,000."], 0, "For the first time all money will go to a charity. Beating £15,000 is only a hope."),
    ]))

# ───────────────────────── Test 18 ─────────────────────────
T(n=18, title="Volunteering at a Wildlife Park",
  p1=dict(title="Volunteer enquiry", context="You will hear a young man phoning a wildlife park about volunteer work.",
    voices={"A": "bf_emma", "B": "bm_lewis"}, names={"A": "Coordinator", "B": "Caller"},
    lines=[
      ("A", "Oakfield Wildlife Park, volunteer office. This is Helen."),
      ("B", "Hello, Helen. I read that you're looking for volunteers this summer, and I'd like to find out more."),
      ("A", "Lovely. We have a few different roles. The most popular is working with the animals, but for that you need to be at least eighteen and stay for a minimum of four weeks."),
      ("B", "I'm nineteen, but I can only do three weeks, unfortunately."),
      ("A", "In that case, the visitor team might be better. You'd be giving information to visitors, helping at events and running activities for children. The minimum for that is two weeks."),
      ("B", "That sounds great, actually. I'm studying to be a teacher."),
      ("A", "Perfect. Volunteers work five days a week, from nine until four. We don't pay a wage, but we provide lunch every day, and we also give you a free uniform."),
      ("B", "Is accommodation available?"),
      ("A", "We have a few rooms in a shared house near the park. They cost forty pounds a week, which is much cheaper than anywhere else nearby. But they go quickly."),
      ("B", "I'd definitely be interested in a room. How do I apply?"),
      ("A", "You fill in a form on our website and send it with a short letter explaining why you want to volunteer. We'll also need the name of someone who can give you a reference, such as a teacher or an employer."),
      ("B", "When's the deadline?"),
      ("A", "The thirtieth of April. We hold interviews in May, usually by video call."),
      ("B", "And is there any training?"),
      ("A", "Yes, everyone does a two-day training course in the first week. It covers safety, and how to answer the most common questions from visitors."),
      ("B", "That's really helpful. Thank you, Helen."),
    ],
    form="Oakfield Wildlife Park: volunteer notes",
    qs=[
      ("Recommended role: ______ team", ["visitor"], "He can only stay three weeks, so the visitor team (minimum two weeks) is suggested."),
      ("Minimum stay for this role: ______ weeks", ["2", "two"], "'The minimum for that is two weeks.'"),
      ("Provided: lunch and a free ______", ["uniform"], "'we provide lunch every day, and we also give you a free uniform'."),
      ("Room in shared house: £______ per week", ["40", "forty", "£40"], "'They cost forty pounds a week'."),
      ("Apply: online form and a short ______", ["letter"], "'send it with a short letter explaining why you want to volunteer'."),
      ("Application deadline: ______ April", ["30", "30th", "thirtieth"], "'The thirtieth of April.'"),
      ("Training topics: ______ and visitors' questions", ["safety"], "'It covers safety, and how to answer the most common questions'."),
    ]),
  p2=dict(title="A new city bus service", context="You will hear a transport manager talking at a public meeting about a new bus service.",
    voices={"A": "bf_isabella"}, names={"A": "Manager"},
    lines=[
      ("A", "Good evening. Thank you all for coming. I'm here to explain the new Number Nine bus service, which will start running on the first of September."),
      ("A", "The main reason for introducing this service is the new hospital on the east side of the city. At the moment, people living in the northern suburbs have to change buses twice to get there. The Number Nine will take them directly."),
      ("A", "Buses will run every fifteen minutes during the day, and every thirty minutes in the evening. We originally planned to stop the service at ten p.m., but after speaking to hospital staff, many of whom work late shifts, we've extended it to midnight."),
      ("A", "All the buses on this route will be electric. They're quieter and cleaner, and although they cost more to buy, they're much cheaper to run."),
      ("A", "There will be a few changes to existing stops. The stop outside the post office on King Street will move about fifty metres, to the front of the cinema. This is to make room for a new cycle lane."),
      ("A", "As for tickets, prices will be the same as on other city routes. However, from September you'll also be able to pay by tapping a bank card or phone on the reader as you get on. Cash will still be accepted, but drivers won't be able to give change."),
      ("A", "For the first two weeks, travel on the Number Nine will be completely free, so that people can try it out. We hope this will encourage more people to leave their cars at home."),
      ("A", "We'd really like your opinions on the timetable. There's a survey on the city council website, and it's open until the end of this month. Now, I'm happy to take any questions."),
    ],
    qs=[
      ("Why is the Number Nine service being introduced?", ["to reduce traffic in the city centre", "to connect the suburbs to a new hospital", "to replace an old bus route"], 1, "The main reason is the new hospital; northern suburbs will get a direct route."),
      ("Why will buses run until midnight?", ["Hospital staff work late.", "The cinema closes late.", "Students asked for it."], 0, "After speaking to hospital staff who work late shifts, the service was extended to midnight."),
      ("What does the speaker say about the electric buses?", ["They are cheaper to buy.", "They are cheaper to run.", "They carry more passengers."], 1, "'although they cost more to buy, they're much cheaper to run'."),
      ("Why is the King Street stop moving?", ["The post office is closing.", "The cinema asked for it.", "A cycle lane is being built."], 2, "'This is to make room for a new cycle lane.'"),
      ("Passengers paying with cash", ["will not get change.", "will pay a higher price.", "cannot use the service."], 0, "'Cash will still be accepted, but drivers won't be able to give change.'"),
      ("During the first two weeks, the service will be", ["reduced.", "free.", "only for hospital staff."], 1, "'travel on the Number Nine will be completely free'."),
    ]))


def compact(t):
    """import_listening_test() uchun JSON."""
    def part(p, k):
        d = {"title": p["title"], "context": p["context"], "audio": f"/audio/listening/{t['n']}-{k}.mp3",
             "names": p["names"], "script": [[s, x] for s, x in p["lines"]]}
        if k == 1:
            d["form"] = p["form"]
            d["qs"] = [[q, a, e] for q, a, e in p["qs"]]
        else:
            d["qs"] = [[q, o, i, e] for q, o, i, e in p["qs"]]
        return d
    return {"n": t["n"], "title": t["title"], "p1": part(t["p1"], 1), "p2": part(t["p2"], 2)}


if __name__ == "__main__":
    want = {int(a) for a in sys.argv[1:]}
    print("-- Mocklify: IELTS Listening testlari (build_listening.py). Audio fayllar /audio/listening/ ichida.")
    for t in TESTS:
        if want and t["n"] not in want:
            continue
        s = json.dumps(compact(t), ensure_ascii=False, separators=(",", ":")).replace("'", "''")
        print(f"select public.import_listening_test('{s}'::jsonb);")
