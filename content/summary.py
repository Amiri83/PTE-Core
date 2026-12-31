# Summarize Spoken Text. One sentence per line.
# points: label | word beginnings, any one of which shows that the summary mentions the point
# keys: sample keywords for the notes. model: a sample summary of 20 to 30 words
SETS = [
dict(title="Changes to garbage pickup", kind="City announcement", voice="af_heart", text="""
Hello, this is a message from the city about changes to your garbage collection.
Starting on Monday, March third, regular garbage will be picked up every two weeks instead of every week.
Food scraps and recycling will still be collected weekly, so please don't change what you do with those.
Now, I know some of you are worried about the smell, especially in summer.
The best thing you can do is put all your food waste, including meat and bones, in the green bin.
That's really the reason for this change.
When we looked inside people's garbage last year, almost half of it was food that could have been turned into compost.
In cities that have already made this switch, the amount of garbage going to the landfill dropped by about a third.
Families with young children, or with medical needs, can ask for a larger garbage bin at no charge.
You can do that on our website, or by calling city hall before the end of February.""",
points=["Garbage pickup moves to every two weeks|two week|every two|every second|biweekly|bi-weekly|less often|less frequent", "Food waste goes in the green bin or compost|food|compost|green bin|organic", "The aim is to cut landfill waste|landfill|reduc|cut|less waste|less garbage"],
keys="garbage: every 2 wks, Mar 3 / food + recycling: still weekly / half = food → compost / landfill ↓ 1/3 / big bin free: kids, medical",
model="Garbage will be collected every two weeks because the city wants residents to put food waste in the green bin and reduce the amount going to landfill."),

dict(title="Working from home, two years later", kind="Workplace talk", voice="am_michael", text="""
Two years ago, our company let everyone work from home full time, and I'd like to share what we learned.
At first, the results looked wonderful.
People saved an hour or more of travel every day, and the amount of work we finished actually went up.
But after about eight months, we noticed something else.
New employees were struggling.
They didn't know who to ask for help, and they felt uncomfortable sending a message about every small question.
Several of them left before their first year was over, and when we asked why, they said they had felt alone.
So last spring we tried a different plan.
Everyone now comes in on Tuesdays and Wednesdays, and works wherever they like on the other days.
New staff also sit beside an experienced colleague for their first month.
Since then, hardly anyone has left, and people still get most of the benefits of working at home.
For us, the mix has worked better than either extreme.""",
points=["Working from home raised productivity or saved time|productiv|saved time|travel|more work|efficien|benefit", "New employees felt alone and left|new employee|new staff|new worker|newcomer|alone|lonely|isolated|lonel", "A mix of home and office days works best|mix|hybrid|two days|office|combin|both"],
keys="WFH 2 yrs / + travel, work ↑ / 8 mo: new staff alone → left / now Tue–Wed office + buddy / mix = best",
model="Although working from home saved time, new employees felt alone and some left, so the company now uses a mix of office and home days, which works better."),

dict(title="Why bees are moving to rooftops", kind="Radio talk", voice="bf_emma", text="""
If you look up in many large cities today, you might be surprised to find thousands of bees living on the roof.
Hotels, offices, and even libraries have started keeping them.
You'd think the countryside would be a better home, but that isn't always true.
On many farms, only one crop is grown for miles, so bees have plenty of food for a few weeks and then almost nothing.
Farm chemicals can also harm them.
A city is different.
Between the parks, the gardens, and the flowers on people's balconies, something is in bloom from early spring until late fall.
As a result, city bees often produce more honey than their country cousins.
There is a problem, though.
Honeybees are very hungry, and when there are too many of them, wild bees can't find enough to eat.
So experts say that if you'd really like to help, don't buy a hive.
Plant flowers instead.""",
points=["Bees do well in cities or on rooftops|cit|urban|roof", "Cities offer more varied flowers than farms|flower|plant|bloom|food|variety|garden", "Too many honeybees hurt wild bees|wild|too many|compet"],
keys="bees on city roofs / farms: 1 crop, chemicals ✗ / city: flowers spring–fall → more honey / BUT too many → wild bees hungry / plant flowers, not hive",
model="Honeybees often do better in cities than on farms because flowers bloom longer, but too many hives harm wild bees, so planting flowers helps more."),

dict(title="A first-time tenant's rights", kind="Advice talk", voice="af_bella", text="""
If you're renting an apartment for the first time, there are a few things you should do before you unpack a single box.
First, walk through every room with the landlord and write down any damage you see.
Take photos, too, and make sure the date shows.
It feels a bit awkward, I know, but it takes ten minutes, and it's the best protection you have.
When you move out, the landlord may want to keep part of your deposit to pay for repairs.
If you can prove that the scratch on the floor was there on the first day, that conversation will be very short.
Second, put every request in writing.
If the heater breaks and you only mention it in the hallway, there's no record that you ever asked.
A short email is enough.
And finally, read the part of your lease about ending it early.
Most of the disputes I see come from people who never looked at that page.""",
points=["Record damage with notes or photos before moving in|damage|photo|picture|record|inspect", "Put requests in writing|writing|written|email", "Read the lease rules, especially about ending it|lease|contract|agreement"],
keys="1st rental / walk through + photos + date → deposit / requests: in writing, email / read lease: ending early",
model="New tenants should photograph any damage before moving in, put all requests in writing, and read the lease carefully to protect their deposit and avoid disputes."),

dict(title="The library of things", kind="Community talk", voice="am_fenrir", text="""
Think about the last time you used a drill.
On average, a person who owns one uses it for less than fifteen minutes in its whole life.
That idea is what started our library of things.
We're not a normal library.
We don't have a single book.
What we have is about six hundred objects that people need now and then but don't really need to own: tools, tents, cake pans, sewing machines, even a karaoke system.
Members pay forty dollars a year and can borrow up to five items a week.
Almost everything was donated by neighbours who were clearing out their garages.
We expected people to join in order to save money, and they do.
But when we asked our members last fall, many said the best part was something else.
Every Saturday, volunteers show people how to use the tools or repair things at home, and that's where neighbours who had never spoken become friends.""",
points=["People borrow objects or tools instead of owning them|borrow|lend|loan|share|sharing", "It saves money|money|cheap|cost|afford|sav|fee|$", "It brings neighbours together|neighbo|communit|friend|social|connect"],
keys="library, no books / 600 things: tools, tents / $40/yr, 5 per wk / donated / save $ + Sat. workshops → friends",
model="A community library lends donated tools and household items instead of books, which helps members save money and, more importantly, brings neighbours together at weekly workshops."),

dict(title="Sleep and shift work", kind="Health and safety talk", voice="am_michael", text="""
Today I want to talk about something that affects many of you on the night shift, and that's sleep.
Your body has a kind of clock, and it's set mostly by light.
When you drive home at seven in the morning with the sun in your eyes, that clock gets a clear message that it's time to wake up.
Then you go to bed, and you wonder why you're staring at the ceiling.
So try wearing dark glasses on the way home, and keep your bedroom as dark as you can.
The next thing is routine.
Going to bed at the same time matters even on your days off, although I understand that's hard if you have a family.
Lastly, be careful with coffee.
It stays in your body for hours, so have it at the beginning of your shift, and not at the end.
None of this is complicated, but workers who are well rested make far fewer mistakes, and they get home safely.""",
points=["Light affects sleep, so avoid it or keep it dark|light|dark|sun", "Keep a regular routine|routine|regular|same time|schedule", "Avoid coffee late in the shift|coffee|caffeine"],
keys="night shift sleep / body clock = light → dark glasses, dark room / same bedtime, days off too / coffee: start of shift only / rest → fewer mistakes",
model="Night workers can sleep better and work more safely if they avoid morning light, keep a regular bedtime, and drink coffee only early in their shift."),

dict(title="How a small bakery survived", kind="Business story", voice="af_heart", text="""
Five years ago, a big supermarket opened across the street from my bakery, and it sold bread for half my price.
My first idea was to lower my own prices.
That was a mistake.
I worked longer hours, I sold a little more, and at the end of the month I had less money than before.
So I sat down and asked myself what the supermarket couldn't do.
Well, it couldn't know its customers.
I started asking people what they missed, and the answers surprised me.
Many of them had grown up in other countries, and they wanted the bread their grandmothers used to make.
So each month we choose one country, and a customer teaches us a family recipe.
We put that person's name and photo in the window.
Now people line up on Saturday mornings, and I charge more than I did before.
I didn't win by being cheaper.
I won by being different.""",
points=["A supermarket with lower prices became a competitor|supermarket|compet|big store|large store|cheap", "Lowering prices failed|lower|cut|price", "Customers' family recipes made it different and successful|recipe|customer|different|unique|international|countr"],
keys="supermkt opens, ½ price / lowered prices ✗ less $ / asked customers → bread from home countries / monthly family recipe / different > cheaper",
model="When a supermarket opened nearby, lowering prices failed, but the bakery succeeded by offering something different: special breads made from its customers' own family recipes."),

dict(title="Learning a language as an adult", kind="Lecture for the public", voice="bm_george", text="""
Many adults believe that they're simply too old to learn a new language, but the research tells a more interesting story.
It's true that young children usually end up with a better accent.
Their ears are open to new sounds in a way that ours are not.
But in the first year or two, adults actually learn faster.
They already know how grammar works, they can read, and they can plan their own study.
So why do so many of them give up?
The answer seems to be fear.
Children don't mind making mistakes, while adults hate looking foolish, so they stay quiet, and they lose the practice they need most.
In one study, adults who spoke for only ten minutes a day with a partner improved twice as much as those who studied alone with a book.
So if you're learning a language, don't worry about your age.
Worry about how often you open your mouth.""",
points=["Adults can learn well or quickly|adult|age|old", "Fear of mistakes holds them back|fear|afraid|mistake|embarrass|shy|scared", "Regular speaking practice matters most|speak|practi|talk|convers"],
keys="adults too old? ✗ / kids: accent; adults: faster at first / give up b/c fear of mistakes / 10 min/day speaking = 2× / speak often",
model="Adults can learn languages quickly at first, but fear of making mistakes keeps them silent, so regular speaking practice matters much more than age."),

dict(title="Preparing for an earthquake", kind="Public safety talk", voice="af_bella", text="""
We live in a region where a strong earthquake is a question of when, and not if.
And after a big one, it may take emergency teams three days or longer to reach you.
So the goal is simple.
Your family should be able to look after itself for at least seventy-two hours.
Start with water, because that's what people forget.
You need four litres per person per day.
Add food that doesn't need cooking, a flashlight, a radio, and any medicine you take regularly.
Now, the second part costs nothing, and most families skip it.
Make a plan.
Phone lines will be busy, so decide today where you'll meet, and choose a relative in another city that everyone can contact.
It's often easier to reach someone far away than someone across town.
Finally, take a look at your bedroom.
If there's a heavy bookshelf beside the bed, attach it to the wall tonight.""",
points=["Families should be ready to manage for three days|three day|72|seventy-two|themselves|itself|prepar", "Store water, food and supplies|water|food|suppl|kit", "Agree on a meeting place and contact|plan|meet|contact|relative"],
keys="earthquake: when, not if / help 3 days+ / 72 hrs: 4 L water pp/day, food, light, radio, meds / plan: meet place + relative far away / shelves → wall",
model="Because help may take three days after an earthquake, families should store water, food and supplies, agree on a meeting place, and secure heavy furniture."),

dict(title="Repair cafes", kind="Radio report", voice="am_fenrir", text="""
On the first Sunday of every month, the hall behind Saint Mark's Church fills up with broken toasters.
This is a repair cafe, where volunteers fix things for free while the owners sit beside them and watch.
And that second part is important.
The organizers don't want to be a free repair shop.
They'd like people to learn that a machine with one broken part is not garbage.
Last year, they repaired more than nine hundred objects, from lamps to laptops.
About one in three couldn't be saved, usually because the company had glued the case shut, or no longer sold the parts.
That's why the group has now started writing to the government.
They're asking for a law that would force companies to sell spare parts for at least ten years.
Until then, they'll keep doing it one toaster at a time.
And they're looking for volunteers, especially anyone who knows how to sew.""",
points=["Volunteers repair things for free|volunteer|repair|fix", "Owners learn that broken things are not garbage|learn|teach|waste|garbage|throw|show", "They want a law about spare parts|law|parts|government|compan"],
keys="repair cafe, 1st Sun / volunteers fix free, owners watch + learn / 900 fixed; 1/3 no: glued, no parts / want law: parts 10 yrs",
model="At monthly repair cafes, volunteers teach people to fix broken items instead of throwing them away, and they want a law making companies sell spare parts."),

dict(title="A better way to run meetings", kind="Workplace training", voice="af_heart", text="""
Let me ask you something.
How many hours did you spend in meetings last week, and how many of those hours were useful?
When we asked our staff that question, they said less than half.
So we made three small rules, and I'd like you to try them.
Rule number one, no agenda, no meeting.
If the person inviting you can't write down what needs to be decided, then an email is probably enough.
Rule number two, invite fewer people.
Once there are more than eight of you in a room, two or three will do all the talking, and everyone else will be checking their phones.
And rule number three, stop five minutes early, and use that time to say who's going to do what, and by when.
That last one made the biggest difference for us.
We now have a third fewer meetings than we did in January, and nobody has asked to bring the old ones back.""",
points=["Many meetings waste time|waste|useful|useless|time|effective|efficient|better|productive", "Have an agenda|agenda|purpose|decid", "Invite fewer people|fewer|small|less people|eight", "End by agreeing who does what|who|task|action|end|finish|assign|responsib"],
keys="mtgs: < ½ useful / 1 no agenda → email / 2 max 8 people / 3 end 5 min early: who, what, when ★ / mtgs ↓ 1/3",
model="Meetings become more useful when they have a clear agenda, include fewer people, and end early so everyone knows who will do each task."),

dict(title="Why the lake turned green", kind="Environment talk", voice="bf_emma", text="""
People who've had cottages on this lake for fifty years will tell you that you used to be able to see the bottom.
Now, by the middle of August, the water looks like pea soup.
What you're seeing is algae, which are tiny plants, and they're growing because we're feeding them.
When it rains, fertilizer from lawns and farms washes down into the lake, and it does for the algae just what it does for the grass.
The trouble begins when the algae die.
As they break down, they use up the oxygen in the water, and the fish can't breathe.
The good news is that lakes can recover.
On the north shore, twelve families stopped using fertilizer, and let bushes and tall grass grow along the water, where the roots catch what the rain carries.
Within four summers, the water there was noticeably clearer.
So we're asking every owner to leave five metres along the shore alone.""",
points=["Algae have made the lake green|algae|green", "Fertilizer washing in is the cause|fertili|chemical|lawn|farm", "Fish are harmed by lack of oxygen|fish|oxygen|harm", "Plants on the shore can help it recover|plant|bush|grass|shore|recover|natural"],
keys="lake green = algae / rain: fertilizer → lake / algae die → O2 ↓ → fish ✗ / fix: no fert. + bushes on shore, 4 yrs clearer / leave 5 m",
model="Fertilizer washing into the lake feeds algae, which harm fish by using oxygen, but letting plants grow naturally along the shore can make the water clear again."),

dict(title="Hiring for attitude", kind="Business talk", voice="am_michael", text="""
I've been hiring people for restaurants for twenty years, and for the first ten I did it badly.
I used to look at experience, and nothing else.
If somebody had worked in a famous kitchen, I gave them the job on the spot.
Some of them were excellent cooks, but they shouted at the servers, they came in late, and good people quit because of them.
One day I was desperate, and I hired a young man who'd never worked in a restaurant in his life.
What he did have was good manners, and he asked questions about everything.
Within six months, he was the best person on the team.
That's when I understood that I can teach someone to cut an onion, but I can't teach them to be kind.
So now I invite people for a trial shift, and I don't watch their hands.
I watch how they treat the person washing the dishes.""",
points=["Hiring only for experience caused problems|experience|skill", "Attitude or kindness matters more|attitude|kind|manner|character|personalit|behav|treat", "Skills can be taught|teach|taught|train|learn"],
keys="20 yrs hiring / before: experience only → rude, late, others quit / young man, 0 exp, polite, curious → best / teach skills ✓ kindness ✗ / trial shift: how they treat dishwasher",
model="After years of hiring for experience, a restaurant manager learned that attitude matters more, because cooking skills can be taught but kindness cannot."),

dict(title="Walking school buses", kind="Community news", voice="af_bella", text="""
Thirty years ago, most children in this neighbourhood walked to school.
Today, it's about one in five.
And because so many parents drive, the street in front of the school has become so busy that other parents feel it isn't safe to let their children walk.
So they drive, too.
It's a circle.
To break it, a group of parents has started what they call a walking school bus.
There's no actual bus.
Two adults walk along a fixed route every morning, stopping at certain corners at certain times, and the children join the line as it passes.
They began with six children in September, and now there are forty-one.
Teachers say the kids who walk arrive more awake and ready to learn.
And there's been a bonus for the parents.
Each one only has to walk one morning every two weeks, so they've got more time than they did when they were driving.""",
points=["Too many parents drive, so the street is unsafe or busy|driv|car|traffic|busy|unsafe|safe", "Adults walk groups of children along a fixed route|walk|group|route", "Children arrive ready to learn and parents save time|awake|ready|learn|time|alert|benefit"],
keys="30 yrs ago walk; now 1 in 5 / cars → unsafe → more cars (circle) / walking bus: 2 adults, fixed route / 6 → 41 kids / awake; parents + time",
model="To reduce traffic near a school, parents take turns walking groups of children along a fixed route, so pupils arrive alert and families save time."),

dict(title="Buying a used car", kind="Consumer advice", voice="am_fenrir", text="""
Buying a used car makes a lot of sense, because a new one loses about a fifth of its value in the first year.
But you've got to do a little homework.
Before you even go to see the car, pay for a history report.
It costs around fifty dollars, and it'll tell you whether the car has been in an accident, or if the owner still owes money on it.
That last one catches a lot of people.
If there's a loan on the car, the bank can come and take it from you, even though you've paid the seller.
Next, have your own mechanic look at it.
If the seller says there's no time for that, or that another buyer is coming in an hour, just walk away.
There'll always be another car.
And see it in daylight, when it's dry, since rain can hide scratches and bad paint.""",
points=["Used cars are good value|used|value|cheap|second-hand", "Get a history report|report|history|accident|loan", "Have your own mechanic check it|mechanic|inspect|check", "Do not be rushed|rush|pressur|walk away|hurry"],
keys="used car ✓ new −20% yr 1 / history report $50: accident? loan? → bank takes it / own mechanic / 'no time' → walk away / see dry, daylight",
model="Before buying a used car, get a history report to check for accidents and loans, have your own mechanic inspect it, and never let sellers rush you."),

dict(title="Volunteering and finding work", kind="Newcomer workshop", voice="af_heart", text="""
When I first came to this country, I sent out more than a hundred applications, and I didn't get a single interview.
I had ten years of experience, but none of it was local, and nobody knew what to make of it.
A friend suggested volunteering, and to be honest, I was a little insulted.
I thought, why would I work for free?
But I was bored at home, so I started helping at a food bank two mornings a week.
Three things happened.
My English got better, because I was talking to real people and not to an app.
I learned small things about how people work here, such as how to disagree politely.
And I met Diane, who ran the place.
Four months later, her cousin's company was looking for an accountant, and she gave them my name.
So don't think of volunteering as working for free.
Think of it as being paid in another way.""",
points=["The speaker could not find work without local experience|job|work|interview|local|experience|newcomer|immigrant", "Volunteering improved language and local knowledge|english|language|culture|learn", "A contact led to a job|contact|connection|network|met|people|recommend"],
keys="100+ applications, 0 interviews / no local exp / volunteered food bank / 1 English ↑ 2 work culture 3 met Diane → job / 'paid another way'",
model="Volunteering helped a newcomer without local experience improve her English, understand workplace culture, and meet a contact who eventually led her to an accounting job."),

dict(title="Tap water or bottled water", kind="Public lecture", voice="bm_george", text="""
Every year, people in this country spend billions of dollars on something that they already have at home for almost nothing, and that is water.
When you ask them why, the most common answer is that bottled water is safer.
In most cities, that just isn't the case.
Tap water here is tested many times a day, and the results are public.
Bottled water is usually checked far less often, and about a quarter of it is, in fact, ordinary city water that has been filtered.
The second reason people give is taste.
That's fair, but the difference comes mostly from temperature.
When we chilled both and covered the labels, seven people out of ten couldn't tell which was which.
And then, of course, there's the plastic.
Most of those bottles are never recycled.
So put a jug in your refrigerator, buy one good bottle, and fill it yourself.""",
points=["Tap water is as safe as bottled|safe|tested", "It tastes similar when cold|taste|flavo", "Bottled water costs more|money|cost|expensive|cheap|spend", "Plastic bottles create waste|plastic|recycl|waste|environment"],
keys="$ billions on bottled / safer? ✗ tap tested many ×/day / ¼ = city water / taste = temp; 7 of 10 can't tell / plastic ✗ / jug in fridge",
model="Tap water is safe, tested often, and tastes the same when chilled, so buying bottled water wastes money and creates plastic that is rarely recycled."),

dict(title="Community gardens at the hospital", kind="News feature", voice="bf_emma", text="""
Behind Riverside Hospital, where there used to be a parking lot, patients are now growing tomatoes.
The garden opened three years ago as an experiment.
A nurse named Olivia Grant had noticed that people recovering from surgery spent nearly all day in bed, even though moving would help them heal.
They didn't want to walk up and down a hallway, and who can blame them?
But they were happy to go outside to see whether their beans had come up.
The hospital compared two groups of patients, and those who used the garden went home, on average, a day and a half earlier.
They also asked for less pain medicine.
The staff use it as well, and many say that ten quiet minutes among the plants gets them through a long shift.
The project costs very little, since local gardeners give their time.
Two other hospitals are now planning gardens of their own.""",
points=["A hospital made a garden for patients|garden|plant", "It gets patients moving|mov|active|activit|exercis|outside|outdoor|walk", "Patients recover faster|recover|faster|earlier|sooner|heal|pain", "Staff benefit or other hospitals copy it|staff|nurse|other hospital|worker"],
keys="hospital garden, was parking lot / nurse: patients in bed all day / garden → move → home 1.5 days earlier, less pain meds / staff relax / cheap, 2 more hospitals",
model="A hospital garden encourages patients to move, so they recover faster and need less pain medicine, while staff relax there and other hospitals plan to copy it."),

dict(title="The four-day week trial", kind="Business news", voice="am_michael", text="""
Last year, sixty companies took part in an experiment that many bosses said could never work.
Their employees worked four days a week instead of five, for exactly the same pay.
The idea was simple.
People would get one hundred percent of their salary for eighty percent of the time, as long as they produced the same amount of work.
So, did they manage it?
For the most part, yes.
Sales stayed about the same, and sick days fell by more than half.
Workers said they were less tired, and saw more of their families.
It wasn't perfect, though.
In shops and call centres, where someone always has to be there, managers had to hire extra staff, and a few companies gave up after three months.
Still, when the trial ended, fifty-four of the sixty decided to continue.
It seems that in many offices, the fifth day was mostly meetings.""",
points=["Companies tried a four-day week for the same pay|four-day|four day|shorter|same pay|same salary", "Results stayed the same and workers were healthier|sick|health|tired|productiv|sales|happ|same", "It was harder for shops and call centres|shop|call cent|store|extra|difficult|harder|service", "Most companies kept it|most|continu|kept|keep"],
keys="60 co. / 4 days, same pay, same output / sales = ; sick days ↓ ½ / shops, call ctrs: extra staff, some quit / 54 of 60 continue",
model="In a trial, most companies kept the four-day week because sales stayed steady and workers were healthier, although shops and call centres found it difficult."),

dict(title="Phone calls from your bank", kind="Crime prevention talk", voice="af_bella", text="""
Imagine that your phone rings, and the screen shows the name of your bank.
A polite voice says that someone is stealing from your account right now, and that you need to act quickly.
Most people would believe it, and that's why this trick works.
It's surprisingly easy for criminals to make any name they like appear on your screen.
What they're really using is fear, because when we're frightened, we stop thinking.
So here's what I tell everyone, including my own parents.
A real bank will never ask for your password or for the code that arrives by text.
And it'll never ask you to move your money to a so-called safe account.
If you get a call like that, hang up.
You won't offend anybody.
Then find the number on the back of your card and call it yourself.
If there really is a problem, they'll be able to see it.""",
points=["Criminals pretend to be your bank|criminal|scam|fraud|pretend|fake|thie", "They use fear and urgency|fear|scare|quick|urgent|frighten|pressur|panic", "Never share a password or code|password|code|information|detail", "Hang up and call the bank yourself|hang up|call|number"],
keys="call shows bank name = fake / fear → stop thinking / bank never asks: password, text code, move $ / hang up → call # on card",
model="Criminals pretend to be your bank and use fear, so never share passwords or codes; instead, hang up and call the number on your card."),
]
