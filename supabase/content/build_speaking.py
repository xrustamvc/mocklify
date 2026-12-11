"""IELTS Speaking testlari (Mocklify uchun original). Har bir test:
Part 1: mavzu + 4 savol, Part 2: cue card (1 daqiqa tayyorgarlik, 2 daqiqa gapirish), Part 3: mavzu + 4 savol.
python3 build_speaking.py [n ...] -> import_speaking_test(...) qatorlari.
Imtihonchi ovozi: apps/web/public/audio/speaking/{n}/{key}.mp3 (make_speaking_audio.py)."""
import json, sys

TESTS = []

def T(n, title, p1, p1q, card, bullets, explain, p3, p3q):
    TESTS.append(dict(n=n, title=title, p1=dict(topic=p1, qs=p1q),
                      p2=dict(card=card, bullets=bullets, explain=explain),
                      p3=dict(topic=p3, qs=p3q)))

T(4, "Hometown and Public Transport", "your hometown", [
    "Where is your hometown?",
    "What do you like most about living there?",
    "Has your hometown changed much since you were a child?",
    "Would you like to live there in the future? Why or why not?"],
  "Describe a journey you often make by public transport.",
  ["where you go", "what kind of transport you use", "how long the journey takes"],
  "and explain how you feel about this journey.",
  "public transport in cities", [
    "Why do some people prefer driving to using public transport?",
    "What could city governments do to encourage people to use buses and trains?",
    "How do you think transport in cities will change in the next twenty years?",
    "Should public transport be free? Why or why not?"])

T(8, "Hobbies and Free Time", "free time", [
    "What do you usually do in your free time?",
    "Do you prefer spending free time alone or with other people?",
    "Did you have the same hobbies when you were younger?",
    "Is there a new hobby you would like to try?"],
  "Describe a hobby that you enjoy.",
  ["what the hobby is", "when and how you started it", "how often you do it"],
  "and explain why you enjoy it.",
  "leisure and modern life", [
    "Why do you think some people have no time for hobbies?",
    "Are hobbies more important for children or for adults?",
    "How has technology changed the way people spend their free time?",
    "Should employers encourage their staff to have hobbies?"])

T(12, "Weather and the Seasons", "the weather", [
    "What's the weather usually like where you live?",
    "Which season do you like best?",
    "Does the weather ever affect your mood?",
    "Do you check the weather forecast every day?"],
  "Describe a day when the weather was perfect for something you did.",
  ["when it was", "where you were", "what you did that day"],
  "and explain why the weather made the day special.",
  "climate and lifestyle", [
    "How does the climate of a country influence the way people live?",
    "Do you think people in hot countries and cold countries have different personalities?",
    "How are changes in the climate affecting people today?",
    "What can individuals do to reduce their impact on the climate?"])

T(16, "Food and Cooking", "food", [
    "What kind of food do you like to eat?",
    "Do you often cook at home?",
    "Is there any food you didn't like as a child but enjoy now?",
    "Do you prefer eating at home or in restaurants?"],
  "Describe a meal that you remember well.",
  ["where you had it", "who you were with", "what you ate"],
  "and explain why this meal was memorable.",
  "eating habits", [
    "How have eating habits changed in your country in recent years?",
    "Why is fast food so popular with young people?",
    "Should schools teach children how to cook?",
    "Do you think traditional food will disappear in the future?"])

T(20, "Friends and Social Life", "friends", [
    "Do you have a lot of friends?",
    "How often do you see your friends?",
    "What do you usually do together?",
    "Is it easy for you to make new friends?"],
  "Describe a friend who has helped you.",
  ["who this friend is", "how you met", "how this friend helped you"],
  "and explain why this help was important to you.",
  "friendship", [
    "What qualities make someone a good friend?",
    "Is it possible to have real friendships online?",
    "Why do people sometimes lose touch with old friends?",
    "Are friendships more important to young people or to older people?"])

T(24, "Technology at Home", "technology", [
    "What kinds of technology do you use every day?",
    "Do you use your phone more for work or for fun?",
    "Is there any piece of technology you couldn't live without?",
    "Do you think you spend too much time on screens?"],
  "Describe a piece of technology that you find useful.",
  ["what it is", "when you got it", "how you use it"],
  "and explain why it is useful to you.",
  "technology and society", [
    "How has technology changed the way families spend time together?",
    "Do older people find it hard to keep up with new technology? Why?",
    "What are the risks of children using smartphones from a young age?",
    "Will technology create more jobs or fewer jobs in the future?"])

T(28, "Travel and Holidays", "holidays", [
    "Where did you go on your last holiday?",
    "Do you prefer holidays in your own country or abroad?",
    "Who do you usually go on holiday with?",
    "What do you like to do on holiday?"],
  "Describe a trip that you enjoyed.",
  ["where you went", "who you went with", "what you did there"],
  "and explain why you enjoyed this trip.",
  "tourism", [
    "What are the benefits of tourism for a country?",
    "Can tourism cause problems for local people?",
    "Why do some people prefer to travel alone?",
    "How do you think travel will change in the future?"])

T(32, "Work and Studies", "your work or studies", [
    "Do you work or are you a student?",
    "Why did you choose this job or subject?",
    "What do you enjoy most about it?",
    "What would you like to do in the future?"],
  "Describe a skill you learned that is useful in your work or studies.",
  ["what the skill is", "how you learned it", "how long it took"],
  "and explain why this skill is useful.",
  "learning and work", [
    "Which skills will be most important for young people in the future?",
    "Is it better to learn practical skills or to get a university degree?",
    "Why do some people change careers later in life?",
    "Should companies pay for their employees to keep learning?"])

T(36, "Shopping Habits", "shopping", [
    "Do you enjoy shopping?",
    "Do you prefer shopping online or in shops?",
    "What was the last thing you bought?",
    "Is there a shop or market you often go to?"],
  "Describe something you bought recently that you are happy with.",
  ["what it is", "where you bought it", "why you decided to buy it"],
  "and explain why you are happy with it.",
  "consumer society", [
    "Why do people sometimes buy things they don't need?",
    "How does advertising influence what people buy?",
    "Are small local shops disappearing in your country? Why?",
    "Do you think people will shop differently in the future?"])

T(40, "Music and Celebrations", "music", [
    "What kind of music do you like?",
    "When do you usually listen to music?",
    "Did you learn to play a musical instrument as a child?",
    "Is music important at celebrations in your country?"],
  "Describe a celebration or festival that is important in your country.",
  ["what it is and when it happens", "how people prepare for it", "what people do on the day"],
  "and explain why this celebration is important.",
  "traditions", [
    "Why are traditional festivals important for a society?",
    "Are young people as interested in traditions as older people?",
    "How have celebrations changed compared with the past?",
    "Should governments spend money on public celebrations?"])

T(44, "Books and Reading", "reading", [
    "Do you like reading?",
    "What kind of books do you read?",
    "Do you prefer paper books or e-books?",
    "Did you read a lot when you were a child?"],
  "Describe a book that you enjoyed reading.",
  ["what the book is", "when you read it", "what it is about"],
  "and explain why you enjoyed it.",
  "reading habits", [
    "Why do fewer young people read books today?",
    "What can parents do to encourage children to read?",
    "Will printed books disappear in the future?",
    "Is reading the news online as good as reading a newspaper?"])

T(48, "Sports and Fitness", "sport and exercise", [
    "Do you play any sports?",
    "How do you keep fit?",
    "Which sports are popular in your country?",
    "Did you do sport at school?"],
  "Describe a sports event you watched or took part in.",
  ["what the event was", "where and when it happened", "who you were with"],
  "and explain how you felt about it.",
  "sport in society", [
    "Why do so many people enjoy watching sport?",
    "Are professional athletes paid too much?",
    "What can be done to encourage people to exercise more?",
    "Should sport be compulsory in schools?"])

T(52, "Neighbourhoods and Public Spaces", "your neighbourhood", [
    "Can you describe the area where you live?",
    "Do you know your neighbours well?",
    "What do you like about your neighbourhood?",
    "Is there anything you would change about it?"],
  "Describe a park or public place you like to visit.",
  ["where it is", "how often you go there", "what you do there"],
  "and explain why you like this place.",
  "cities and public spaces", [
    "Why are parks important in cities?",
    "Should cities build more housing or keep more green spaces?",
    "How can public places be made safer?",
    "Do people in cities feel more lonely than people in villages?"])

T(56, "Gifts and Special Occasions", "gifts", [
    "Do you like giving gifts?",
    "What was the last gift you gave someone?",
    "Do you prefer to give money or presents?",
    "Is it easy to choose gifts for your family?"],
  "Describe a gift that you gave to someone.",
  ["who you gave it to", "what the gift was", "why you chose it"],
  "and explain how the person felt about it.",
  "gift giving and special occasions", [
    "Why do people give gifts on special occasions?",
    "Do people spend too much money on gifts nowadays?",
    "Is a handmade gift better than a bought one?",
    "How have special occasions changed in your country?"])

T(60, "Art and Museums", "art", [
    "Do you like art?",
    "Have you ever visited an art gallery or museum?",
    "Did you enjoy drawing or painting when you were a child?",
    "Is there any art in your home?"],
  "Describe a museum or gallery you have visited.",
  ["where it is", "when you went there", "what you saw"],
  "and explain what you thought of it.",
  "art and culture", [
    "Why should children learn about art at school?",
    "Should museums be free for everyone?",
    "How has technology changed the way people experience art?",
    "Is public art, such as statues, important for a city?"])

T(64, "Health and Daily Routines", "your daily routine", [
    "What does a typical day look like for you?",
    "Are you a morning person or an evening person?",
    "Has your routine changed in the last few years?",
    "What do you do to relax at the end of the day?"],
  "Describe a healthy habit you have.",
  ["what the habit is", "when you started it", "how you keep doing it"],
  "and explain how it has helped you.",
  "health and lifestyle", [
    "Why do many people find it difficult to live a healthy life?",
    "Is the government responsible for people's health?",
    "How does stress affect people's health?",
    "Are people healthier today than they were fifty years ago?"])

T(68, "The Environment", "nature", [
    "Do you enjoy spending time in nature?",
    "Are there many green spaces where you live?",
    "Do you do anything to protect the environment?",
    "Did you spend much time outdoors as a child?"],
  "Describe a natural place you have visited.",
  ["where it is", "when you went there", "what you did there"],
  "and explain why this place is special.",
  "the environment", [
    "What are the biggest environmental problems in your country?",
    "Is it the responsibility of individuals or governments to protect the environment?",
    "How can schools teach children to care for nature?",
    "Will people be willing to change their lifestyles to protect the planet?"])

T(72, "Childhood Memories", "childhood", [
    "Where did you grow up?",
    "What games did you like to play as a child?",
    "Who did you spend most of your time with?",
    "Do you think childhood today is different from your childhood?"],
  "Describe a teacher who influenced you.",
  ["who the teacher was", "what subject they taught", "what they were like"],
  "and explain how this teacher influenced you.",
  "education", [
    "What makes a good teacher?",
    "Should children start school at an earlier age?",
    "How has technology changed education?",
    "Is it better to study in a large class or a small class?"])

T(76, "News and the Media", "the news", [
    "How do you usually get the news?",
    "What kind of news are you interested in?",
    "Do you talk about the news with your friends?",
    "Did your family watch the news on TV when you were young?"],
  "Describe a piece of news that interested you.",
  ["what the news was", "how you found out about it", "who you talked to about it"],
  "and explain why it interested you.",
  "the media", [
    "Why do people trust some news sources more than others?",
    "How has social media changed the way people get the news?",
    "Should there be more good news in the media?",
    "How can people check whether a news story is true?"])

T(80, "Future Plans and Ambitions", "plans", [
    "What are you planning to do this weekend?",
    "Do you usually plan things in advance?",
    "What would you like to achieve in the next five years?",
    "Did you have a dream job when you were a child?"],
  "Describe an ambition you have that you haven't achieved yet.",
  ["what the ambition is", "when you first had it", "what you are doing to achieve it"],
  "and explain why this ambition is important to you.",
  "ambition and success", [
    "Is it important for young people to have clear goals?",
    "What does success mean to different people?",
    "Do parents put too much pressure on children to succeed?",
    "Is luck or hard work more important for success?"])

VOICES = ["bf_emma", "bm_george", "bf_isabella", "bm_lewis"]


def script(t):
    """Imtihonchi aytadigan gaplar: kalit -> matn."""
    out = {}
    for i, q in enumerate(t["p1"]["qs"], 1):
        intro = (f"Good morning. In this first part of the test, I'd like to ask you some questions about yourself. "
                 f"Let's talk about {t['p1']['topic']}. ") if i == 1 else ""
        out[f"p1-{i}"] = intro + q
    out["p2-intro"] = ("Now I'm going to give you a topic, and I'd like you to talk about it for one to two minutes. "
                       "Before you talk, you'll have one minute to think about what you're going to say. "
                       "You can make some notes if you wish. Here is your topic. " + t["p2"]["card"])
    out["p2-start"] = "All right? Remember, you have one to two minutes for this. Please start speaking now."
    for i, q in enumerate(t["p3"]["qs"], 1):
        intro = (f"Thank you. We've been talking about your topic, and now I'd like to discuss some more general "
                 f"questions related to this. Let's consider {t['p3']['topic']}. ") if i == 1 else ""
        out[f"p3-{i}"] = intro + q
    out["end"] = "Thank you. That is the end of the speaking test."
    return out


def compact(t):
    return {"n": t["n"], "title": t["title"], "p1": t["p1"], "p2": t["p2"], "p3": t["p3"],
            "audio": f"/audio/speaking/{t['n']}/"}


if __name__ == "__main__":
    want = {int(a) for a in sys.argv[1:]}
    print("-- Mocklify: IELTS Speaking testlari (build_speaking.py)")
    for t in TESTS:
        if want and t["n"] not in want:
            continue
        s = json.dumps(compact(t), ensure_ascii=False, separators=(",", ":")).replace("'", "''")
        print(f"select public.import_speaking_test('{s}'::jsonb);")
