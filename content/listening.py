# Part 3, listening: the types that are not in summary.py, ending.py and dictation.py. One sentence per line.
# Multiple Choice, Multiple Answers: 50 to 90 seconds. + marks the right options
MULTI = [
dict(title="Teaching teenagers about money", kind="Podcast", voice="af_bella", text="""
A lot of parents ask me when they should start talking to their children about money, and my answer is always the same: earlier than you think.
By the time they're fourteen or fifteen, most teenagers have some money of their own, from birthdays, or a weekend job.
The problem is that they have no idea where it goes.
So the first thing I tell them is to write down everything they buy for one month.
Everything, even a bottle of water.
I'm not asking them to change anything yet, just to look at it.
When my own son did this, he was shocked that he'd spent almost sixty dollars on snacks.
Then, once they can see the pattern, I suggest they choose one thing they really want, and work out how many weeks it'll take to save for it.
A goal like that works much better than simply being told to save.
What I don't recommend is giving them a credit card, even one with a low limit.
And I know some experts like those banking apps for teenagers, but honestly, a notebook does the job just as well.""",
q="What does the speaker advise teenagers to do?", o=["+Keep a record of what they spend.", "Stop buying snacks.", "+Save for something specific.", "Get a card with a low limit.", "Use a banking app."],
why="Write down everything for a month, then choose one thing and save for it. The card is not recommended, the app is not needed, and the snacks are only an example."),
dict(title="Why the clinic is changing", kind="Announcement", voice="am_michael", text="""
Good evening, everyone, and thank you for coming.
As you may have heard, the Lakeside Clinic is going to change the way it works from the first of April.
At the moment, you can only see a doctor here if you call at eight in the morning, and we know how frustrating that is, because by ten past eight, all the appointments are usually gone.
In future, you'll be able to book online, up to two weeks ahead.
You can still call us, of course, if you don't use a computer.
We're also going to stay open until eight o'clock on Tuesdays and Thursdays, for people who can't leave work during the day.
Now, somebody asked me earlier whether we'd be moving to the new building beside the mall.
That was discussed, but it turned out to be too expensive, so we're staying where we are.
And unfortunately, we still haven't found another doctor to replace Doctor Shah, who retired in December.
We're hoping to have some news about that in the summer.""",
q="Which changes will begin in April?", o=["+Patients can book appointments online.", "The clinic will move to a new building.", "A new doctor will start.", "+The clinic will be open later on two days.", "Patients will no longer be able to call."],
why="Online booking and late hours on Tuesdays and Thursdays are new. The move was too expensive, the new doctor has not been found, and calling still works."),
dict(title="A year without buying clothes", kind="Radio interview", voice="bf_emma", text="""
Well, it started as a bit of a joke, to be honest.
I was moving house, and I counted forty-one T-shirts.
Forty-one!
So I told my sister I wouldn't buy a single piece of clothing for a year, and she bet me fifty pounds I couldn't do it.
The first two months were awful.
I used to go shopping when I was bored, you see, so suddenly I had these empty Saturday afternoons.
In the end, I joined a choir, which I still go to, and I absolutely love it.
The other thing I learned was how to repair things.
I'd never sewn on a button in my life, and now I can shorten a pair of trousers.
People always ask how much I saved, and I'm afraid I didn't keep a record.
Probably a few hundred pounds, but I spent quite a lot of it on going out with my new friends.
Would I do it again?
Not for a whole year, no.
But these days I wait a week before I buy anything, and usually I find I don't want it any more.""",
q="What did the speaker gain from the experience?", o=["+A new hobby.", "A large amount of savings.", "+A practical skill.", "A better relationship with her sister.", "A job in a clothes shop."],
why="She joined a choir and learned to repair clothes. She did not keep a record of the money and spent much of it."),
dict(title="Advice for new cyclists", kind="Community talk", voice="am_fenrir", text="""
So, you've bought a bicycle, and you'd like to ride it to work.
Great decision.
Let me save you from a few mistakes that almost everybody makes.
Number one: don't try the route for the first time on a Monday morning.
Go on a Sunday, when the streets are empty, and take your time.
You'll often find that the fastest way by car is the worst way by bike, and that there's a quiet street running right beside it.
Number two: people spend hundreds of dollars on special clothes, and honestly, you don't need them.
If it's under half an hour, ride in whatever you wear to work.
What you do need is a good lock, and I mean a really good one.
I'd say spend at least ten percent of the price of the bike on it.
And finally, don't worry about being fit enough.
Start with two days a week.
After a month, those two days will be the ones you look forward to.""",
q="What does the speaker recommend?", o=["+Testing the route on a quiet day.", "Buying special cycling clothes.", "+Spending money on a strong lock.", "Following the same route as by car.", "Cycling every day from the start."],
why="Try the route on a Sunday and buy a really good lock. He says special clothes are unnecessary, the car route is often worst, and two days a week are enough."),
dict(title="The school garden", kind="Report", voice="af_heart", text="""
When Hillside School decided to turn part of its parking lot into a vegetable garden, not everybody was pleased.
Some of the teachers were worried about losing their parking spaces, and the caretaker thought he'd end up doing all the work.
That was three years ago.
Today, every class has its own bed, and the children look after it themselves, even during the holidays, when families take turns to water the plants.
The head teacher told me that the biggest surprise has been in the cafeteria.
Children who used to leave their vegetables on the plate now eat them, because they grew them.
Teachers have noticed something else as well.
Some of the pupils who find it hard to sit still in the classroom are the most patient ones outside.
The garden doesn't produce enough to feed the whole school, and it was never supposed to.
And the parking problem?
Well, several of the teachers now come by bus.""",
q="What effects of the garden does the speaker mention?", o=["+Children eat more vegetables.", "The school saves money on food.", "+Some restless pupils are calmer there.", "The caretaker has more work.", "Pupils get better marks in science."],
why="Children eat what they grew, and pupils who cannot sit still are patient outside. The garden does not feed the school, and the caretaker was only worried at the start."),
dict(title="Choosing a used car", kind="Consumer programme", voice="bm_george", text="""
If you're thinking about buying a used car this spring, here are a few things I've learned the hard way.
First of all, never look at a car in the rain.
Water makes the paint shine, and it hides scratches and small repairs.
Secondly, ask to start the engine when it's cold.
If the seller has already warmed it up for you, that might be kindness, or it might be because the car doesn't like to start in the morning.
People often ask me about the number of kilometres, and yes, it matters, but less than you'd think.
A car that's done two hundred thousand on the highway can be in better condition than one that's done sixty thousand in the city.
What matters far more is whether the owner has kept the service records.
If those are missing, I'd walk away, however nice the seller seems.
And please, take a friend with you.
Not because your friend knows about cars, but because it's much harder to make a silly decision when someone's watching.""",
q="What does the speaker tell buyers to do?", o=["+Check the service records.", "Choose the car with the fewest kilometres.", "+Start the engine before it is warm.", "Look at the car in wet weather.", "Bring a mechanic."],
why="The records matter most, and the engine should be cold. Kilometres matter less, rain hides scratches, and the friend does not need to know about cars."),
]

# Fill in the Blanks: 30 to 60 seconds. [word] is a gap to type
GAPS = [
dict(title="What did you think of the film?", kind="Conversation retold", voice="af_bella", text="""
Last night, my brother and I finally went to see that [powerful] new film about the two sisters.
I liked it from the [beginning], mainly because the story moves between the past and the present.
I have to say, I didn't [expect] the ending at all.
My brother thought that some of the scenes were too slow, and that the whole thing could have been half an hour [shorter].
We both agreed that the music was [beautiful], and we stayed in our seats until the last name had disappeared from the screen.
On the way home, we talked about it for almost an hour.
If you have a free evening [tomorrow], I'd definitely recommend it."""),
dict(title="A message from the dentist", kind="Voicemail", voice="af_heart", text="""
Hello, this is a message from Oakridge Dental for Daniel Brooks.
I'm calling about your [appointment] on Wednesday morning.
[Unfortunately], the dentist is ill, and we have to move it to another day.
We have a free time next Thursday at half past [eleven], or on Friday afternoon.
Could you please call us back to [confirm] which one you prefer?
If you are in pain, let us know, and we'll try to find another dentist who can see you sooner.
Our office is open [until] five o'clock.
We're sorry for the trouble, and thank you for your [patience]."""),
dict(title="Baking with a professional", kind="Cooking show", voice="bf_emma", text="""
Today I'm going to show you how to make a simple apple cake.
You'll need two hundred grams of [flour], three eggs, some butter, and four large apples.
Make sure that the butter is soft [before] you start, or it'll be difficult to mix.
[Separate] the eggs and beat the whites until they're light.
Now, please be [careful] with the sugar, because the apples are already sweet.
Cut the apples into thin slices and place them on top in a circle.
Bake it for forty minutes, and let it cool [completely].
It tastes even better the next day, if there's any [left]."""),
dict(title="Museum tour", kind="Guide", voice="bm_george", text="""
Welcome to the city museum, and thank you for joining this morning's tour.
We'll begin on the [second] floor, with the history of the harbour.
Please don't touch any of the [objects], even the ones that aren't behind glass.
You're [welcome] to take photographs, but without a flash.
The tour takes about fifty minutes, and there'll be an [opportunity] to ask questions at the end.
If you need to leave early, the [stairs] are on your left.
[Although] the café is closed today, you can buy drinks at the entrance."""),
dict(title="Working from a small town", kind="Radio talk", voice="am_michael", text="""
Five years ago, I would never have [believed] that I could do my job from a village with four hundred people.
My [colleagues] are all in Toronto, and I see them twice a month.
The house costs less than half of what I paid for my old [apartment], and there's no traffic at all.
Of course, it isn't perfect.
The internet [occasionally] stops working when there's a storm, and the nearest hospital is an hour away.
But my [neighbours] knew my name after a week.
In the city, that took me eight [years]."""),
dict(title="Changes to the bus", kind="Announcement", voice="am_fenrir", text="""
Attention, all [passengers].
Because of [construction] on Main Street, the number seven bus will take a different route from Monday.
It won't stop at the [library] or at the post office.
The nearest stop will be on Park Avenue, [opposite] the bank.
Passengers who need help getting to the new stop can speak to the driver or call our customer service team.
We expect the work to take about three weeks, depending on the [weather].
Please allow extra time for your [journey], and check our website for the latest information."""),
dict(title="Sleep and memory", kind="Short lecture", voice="af_heart", text="""
We often think of sleep as a time when nothing happens, but the brain is actually very [busy] at night.
While we sleep, it goes through the events of the day and decides what is [important] enough to keep.
In one experiment, students who slept after studying remembered far more than those who stayed [awake].
The two groups had spent exactly the same number of hours with their books.
Even a short nap seemed to have a [positive] effect.
So if you have an exam [tomorrow], the best thing you can do tonight is to close your books and go to bed.
You'll probably [achieve] more that way."""),
dict(title="Renting a hall", kind="Phone call", voice="bf_emma", text="""
Yes, good afternoon, I'm calling to ask about renting the [community] hall for a birthday party.
It'll be on the [fourteenth] of June, and we're expecting about sixty guests.
Is there a [kitchen] that we could use, or do we have to bring the food ready?
I'd also like to know whether chairs and tables are [included] in the price.
We'd need the hall from two in the afternoon until about ten at night, and we'd clean it ourselves afterwards.
And one more thing: is there enough [parking], because some of my relatives are coming from quite far away?
I'd be very [grateful] if you could call me back today."""),
]

# Multiple Choice, Single Answer: 30 to 60 seconds. Choose the paragraph that summarizes the recording best
SINGLE = [
dict(title="Learning from mistakes", kind="Talk", voice="am_michael", text="""
At our company, we used to do what most companies do when something goes wrong.
We looked for the person who was responsible.
And do you know what happened?
People became very good at hiding their mistakes.
So a few years ago, we tried something different.
Once a month, somebody stands up, usually one of the managers, and talks for five minutes about something they got wrong.
Nobody is punished.
We just ask what we could change so that it doesn't happen again.
The number of serious problems has gone down by half, and I think that's because we now hear about the small ones early.""",
o=["+A company reduced serious problems by letting people speak openly about their mistakes instead of punishing them.", "A company now punishes managers once a month when they make mistakes, and the number of problems has fallen.", "A company asked its managers to find the people responsible for mistakes, so that fewer of them are hidden.", "A company found that small mistakes are not important and only discusses the serious ones."],
why="The change was from blaming to talking openly. Nobody is punished, and hearing about small problems early is the reason for the success."),
dict(title="The price of free delivery", kind="Consumer report", voice="af_bella", text="""
Everybody loves free delivery, but of course it isn't really free.
Somebody has to pay the driver, the fuel, and the box.
Usually, the cost is simply hidden in the price of the product.
Online stores know that if something costs forty dollars with free delivery, more people will buy it than if it costs thirty-five plus five for delivery.
It's exactly the same amount.
Many stores also set a minimum, let's say fifty dollars, and we add something we don't need in order to reach it.
So next time, compare the total price, and ask yourself whether you'd have bought that extra pair of socks.""",
o=["Online stores lose money on free delivery, so they have to sell more products such as socks.", "+Free delivery is normally part of the price and makes people spend more, so shoppers should compare totals.", "Customers prefer to pay for delivery separately because they can then see the real cost.", "Delivery has become more expensive because of fuel, so stores now ask for at least fifty dollars."],
why="The cost is hidden in the price, and the minimum makes us buy more. The advice is to compare the total."),
dict(title="Birds in winter", kind="Nature programme", voice="bf_emma", text="""
Every autumn, listeners write to ask me whether they should feed the birds in their garden.
Some people worry that the birds will become lazy and forget how to find food.
There's really no sign of that.
Studies show that even birds with a full feeder nearby get most of their food from nature.
What can be a problem is a dirty feeder.
When many birds eat in the same place, diseases spread quickly.
So by all means, put out some seeds, especially when there's snow on the ground.
But wash the feeder with hot water every week, and if you can't do that, it's better not to have one at all.""",
o=["Birds that are fed in gardens stop looking for food in nature, so people should only feed them in the snow.", "Feeding birds is dangerous because diseases spread, and people should stop doing it.", "+Feeding birds does not make them dependent, but feeders must be cleaned regularly to prevent disease.", "Birds need more food in autumn than in winter, and hot water helps them to drink."],
why="Two points: birds do not become lazy, and a clean feeder is essential."),
dict(title="Asking for directions", kind="Opinion", voice="am_fenrir", text="""
I can't remember the last time somebody stopped me in the street to ask the way.
We all have a map in our pocket now, and it's wonderful.
I'd be lost without mine.
But I do think we've given something up.
When I was travelling in Portugal as a student, I asked an old man for the train station.
He didn't just tell me, he walked there with me, and by the time we arrived, he'd invited me to dinner with his family.
We still write to each other every Christmas.
A phone will always find you the shortest way.
It'll never introduce you to anybody.""",
o=["+The speaker finds phone maps useful but feels that we have lost the chance to meet people.", "The speaker thinks that phone maps are not reliable and prefers to ask older people.", "The speaker once got lost in Portugal because he did not have a phone.", "The speaker believes that travelling was easier when people wrote letters."],
why="He calls the map wonderful, then tells a story about a friendship that a phone could not create."),
dict(title="Short breaks", kind="Workplace advice", voice="af_heart", text="""
Let me guess: when you have a lot to do, you skip your break.
Most of us do, and it feels like the right decision.
But researchers who followed office workers for a month found the opposite.
People who took a five-minute break every hour made fewer mistakes in the afternoon, and they finished at the same time as the others.
There's one condition, though.
Looking at your phone doesn't count.
The workers who spent their break reading messages were just as tired afterwards.
Stand up, look out of the window, or get a glass of water.
It sounds almost too simple, but it works.""",
o=["Workers who take breaks every hour finish later, but they are less tired in the evening.", "Office workers should use their breaks to answer messages so that they have less to do afterwards.", "Skipping breaks is the right decision when there is a lot of work to finish.", "+Short breaks away from screens help people work more accurately without losing time."],
why="Fewer mistakes, same finishing time, and the phone does not count as a break."),
dict(title="The repair bill", kind="Customer call", voice="bm_george", text="""
Hello, my name's Robert Ellis, and I'm calling about the bill for my washing machine.
Your technician came on Monday, and I have to say he was excellent, very polite, and the machine works perfectly again.
Before he came, I was told on the phone that the visit would cost ninety dollars, including the first hour.
He was only here for forty minutes.
But the bill I received this morning says a hundred and sixty-five.
I'm sure it's just a misunderstanding, and I'm happy to pay what we agreed.
Could somebody please look into it and send me a new one?""",
o=["The caller is unhappy with the technician and wants the machine to be repaired again.", "The caller refuses to pay because the technician stayed for only forty minutes.", "+The caller was charged more than the price he was given and asks for a corrected bill.", "The caller wants to thank the company and book another visit for ninety dollars."],
why="The work was excellent. Only the amount is wrong, and he asks for a new bill."),
]

# Highlight Incorrect Words: 20 to 70 seconds. {spoken|printed}
CHANGED = [
dict(title="A film review", kind="Radio presenter", voice="am_michael", text="""
I don't usually enjoy {comedies|cartoons}, so I wasn't expecting much when my daughter asked me to come along last weekend.
But I have to admit that this one made me {laugh|think} from the first minute.
The story is {simple|strange}: two old friends open a bakery, although neither of them can bake.
What I liked most was the {acting|music}, which felt completely natural.
It's a little too long, and the ending is easy to guess.
Still, if you need something {cheerful|careful} on a rainy evening, I'd recommend it."""),
dict(title="Opening of the new bridge", kind="News", voice="af_bella", text="""
After four years of {construction|conversation}, the new bridge across the Mill River opened to traffic this morning.
More than two {thousand|hundred} people came to watch as the mayor cut the ribbon.
The bridge has separate {lanes|lines} for bicycles and buses, which should make the trip into town much faster.
It cost almost ninety million dollars, slightly {less|more} than the city had planned.
The old bridge will stay open to {pedestrians|passengers} until the end of the year, when it'll be taken down."""),
dict(title="Green roofs", kind="Lecture", voice="bf_emma", text="""
In many cities, it's becoming common to cover flat roofs with grass and {plants|paint}.
There are several good reasons for this.
In summer, the soil keeps the building {cool|clean}, so people use less electricity.
When it rains {heavily|hardly}, the roof holds back part of the water, and the streets are less likely to flood.
Green roofs are more expensive to {build|buy}, and they need to be checked twice a year.
However, they last almost twice as {long|large} as ordinary ones, so the owner usually saves money in the end."""),
dict(title="The first day at work", kind="Advice", voice="af_heart", text="""
Starting a new job can be {stressful|successful}, and it's normal to feel nervous.
Try to get a good night's sleep, and leave home {earlier|later} than you think you need to.
On the first day, nobody expects you to know everything.
Write down the {names|numbers} of the people you meet, because you'll forget half of them by lunchtime.
Ask questions, even if they seem {silly|simple}.
And don't compare the new place with your {previous|precious} company all the time, or your colleagues will soon get tired of it."""),
dict(title="A walk in the forest", kind="Health programme", voice="bm_george", text="""
Doctors in several countries have started to {prescribe|describe} something unusual: a walk in the forest.
Research suggests that two hours a week among trees can lower your blood {pressure|pleasure} and improve your mood.
It doesn't seem to matter whether you go once or several times, as long as you reach the {total|title}.
You don't have to walk {fast|far}, either.
Patients are asked to switch off their phones and pay attention to the {sounds|sunshine} around them.
It may not replace medicine, but it's free, and it has no side effects."""),
dict(title="Lost at the airport", kind="Story", voice="am_fenrir", text="""
Two years ago, I almost missed my own {wedding|meeting}.
I was flying home from a business trip, and I fell {asleep|ill} at the airport, right beside the gate.
When I opened my eyes, the plane was already {moving|missing}.
The next flight was full, but a kind {stranger|student} heard me talking to the airline and offered me his seat.
He said he wasn't in a hurry.
I arrived with forty minutes to spare, and naturally, I {invited|advised} him to the party.
He came, too."""),
]
