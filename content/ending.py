# Select Missing Word. One sentence per line; in the last one, [the ending] is replaced by a beep.
# wrong: option ~ why it does not fit. why: how to predict the ending
SETS = [
dict(title="The broken elevator", kind="Building notice", voice="af_heart", text="""
Good morning, everyone, this is a message from the building manager.
As you've probably noticed, the elevator on the north side has stopped working again.
The company came yesterday and found that one part has to be ordered from Germany, and it won't be here until next Thursday.
I realize that's a long time for people on the upper floors, especially if you have groceries or small children.
The south elevator is running normally, but it's going to be busy in the mornings.
So if you live on one of the lower floors, and you're able to, we'd really appreciate it if you could [take the stairs].""",
wrong=["order the part ~ The company does that. It is not a request for tenants.", "leave after Thursday ~ Nobody asks people to leave. Thursday is when the part comes.", "use the north side ~ That is the elevator that is broken."],
why="The speaker wants fewer people in the busy elevator and speaks to the lower floors only. The way to help is the stairs."),

dict(title="A change of recipe", kind="Cooking show", voice="bf_emma", text="""
Now, a lot of people tell me that their bread comes out heavy, and they always blame the oven.
Usually, the oven is fine.
What's happened is that they were in a hurry.
The recipe says to let the dough rest for an hour, but that depends on your kitchen.
In July it might take forty minutes, while in January, in a cold house, it could easily take two hours.
So don't look at the clock.
Look at the dough.
When it's twice the size it was, it's ready, and if it isn't, then all it needs is [more time].""",
wrong=["a hotter oven ~ She says the oven is usually fine.", "more flour ~ Flour is never mentioned.", "a new recipe ~ The recipe is fine. The waiting time changes.", "less water ~ Water is never mentioned."],
why="The whole talk is about waiting long enough. Not ready yet means wait longer."),

dict(title="The night bus", kind="City council report", voice="am_michael", text="""
Three years ago, when we started the night bus, a lot of people said it would be a waste of money.
Nobody would use it, they told us, apart from a few students on the weekend.
Well, here are last year's numbers.
Sixty percent of the passengers were travelling on weeknights, and when we asked where they were going, the most common answer was not a party.
It was work.
They were nurses, cleaners, bakers, and airport staff.
These are people who start or finish at three in the morning, and many of them don't own a car.
So before anyone suggests cancelling this service again, I'd like them to think about who [depends on it].""",
wrong=["pays for the parties ~ He says it was not about parties.", "drives the bus ~ The drivers are not the subject. The passengers are.", "owns a car ~ Many of them do not own one, so this is the opposite of his point."],
why="\"Before anyone suggests cancelling\" is followed by a reason to keep it: these workers need the bus."),

dict(title="Your first performance review", kind="Workplace advice", voice="af_bella", text="""
Most people walk into their yearly review with nothing in their hands, and then they wonder why it didn't go well.
Your manager might look after fifteen people.
She remembers what you did last month, but I promise you, she's forgotten what you did in February.
So start a simple list, today.
Each time you finish a project, or a customer thanks you, write one line with the date.
It takes thirty seconds.
Then, when the review comes, you're not trying to remember a whole year, and you're not just saying that you worked hard.
You can actually [prove it].""",
wrong=["forget it ~ The list is there so that nothing is forgotten.", "ask for less ~ Nothing suggests asking for less work or money.", "thank her ~ Customers thank you. That is a different detail.", "finish it ~ The projects are already finished."],
why="\"Not just saying\" is a contrast. The opposite of only saying something is showing evidence."),

dict(title="Snow tires", kind="Radio advice", voice="am_fenrir", text="""
Every October, I get the same question at the garage.
Do I really need winter tires if it hardly ever snows here?
And I always say that they've got the wrong name.
They shouldn't be called snow tires.
They should be called cold tires.
Ordinary rubber gets hard once the temperature drops below seven degrees, and hard rubber doesn't hold the road, even when the road is completely dry.
Winter tires stay soft.
In our tests, a car with winter tires stopped two car lengths sooner on a cold, dry street.
So don't wait for the first snowfall.
What you should be watching is [the temperature].""",
wrong=["the weather in other cities ~ Other cities are never mentioned.", "the price of rubber ~ Price is not discussed.", "your speed ~ It is good advice, but the talk is about when to change tires."],
why="He says to call them cold tires and gives seven degrees as the limit. \"Don't wait for snow\" means watch something else: how cold it is."),

dict(title="Museum audio guides", kind="Tour introduction", voice="bm_george", text="""
Welcome to the Maritime Museum, and thank you for coming out in the rain.
Before you go in, let me say a word about the audio guide.
It's included in your ticket, and there are two versions.
The full one describes every object in the building, and it takes about three hours.
The short one covers the twenty most important pieces in forty-five minutes.
Now, most visitors choose the long one because they feel they should get everything they've paid for.
Then, around the second floor, I see them sitting on a bench, looking exhausted.
So here's my advice, after eleven years in this job.
Unless you've got the whole afternoon, and very comfortable shoes, go for [the short one].""",
wrong=["the second floor ~ That is where people get tired.", "the full one ~ He has just explained why this is a bad choice for most people.", "a longer ticket ~ There is only one ticket, and the guide is included.", "a guided walk ~ Only two audio versions are offered."],
why="\"Unless you've got the whole afternoon\" is the exception for the long version. Everyone else gets the other choice."),

dict(title="Late fees disappear", kind="Library news", voice="af_heart", text="""
Starting this fall, our library will no longer charge late fees.
Some people have asked whether that means books will never come back.
We worried about that, too, so we looked at other cities that have done it.
What they found was the opposite.
When people owed money, even just a few dollars, they were embarrassed, and they stayed away.
The book stayed at home, and so did the reader.
Once the fees were gone, thousands of old books were returned within weeks, some of them more than twenty years late.
More importantly, the people who'd been avoiding the library [came back].""",
wrong=["paid their fees ~ The fees were gone, so there was nothing to pay.", "bought the books ~ Nobody buys books here. They return them.", "stayed at home ~ That is what they did before the change."],
why="The people had \"stayed away\". \"More importantly\" adds a second good result: the readers return, just like the books."),

dict(title="The quiet colleague", kind="Leadership talk", voice="am_michael", text="""
There's somebody like this on every team.
In meetings, he hardly says a word, and it's easy to think that he isn't interested.
I made that mistake with a man called Peter.
Then one evening I got an email from him with four clear ideas, and every one of them was better than what we'd agreed on that afternoon.
He told me that by the time he'd thought something through, the conversation had already moved on.
So now I send the questions out a day early, and I ask for written answers as well.
We hear from everybody.
Being quiet doesn't mean that a person has nothing [to say].""",
wrong=["to do ~ He is not lazy. The talk is about speaking.", "to lose ~ \"Nothing to lose\" is a common phrase, but it has a different meaning.", "to write ~ He wrote the email. The contrast is with being quiet, not with writing.", "to learn ~ Learning is not the subject."],
why="Quiet is about speaking. The email proved that he had good ideas, so silence does not mean having nothing to say."),

dict(title="Planting trees on a hot street", kind="City planning talk", voice="bf_emma", text="""
On a summer afternoon, two streets in the same city can feel completely different.
Last August, we measured the temperature on Alder Street, which has large old trees on both sides, and on Mill Street, which has none.
The difference was nine degrees.
Trees give shade, of course, but they also release water through their leaves, and that cools the air around them.
Mill Street has more apartments, and more elderly residents, and very few of them have air conditioning.
So when people ask me where we should plant the next five hundred trees, I don't think it's a difficult question.
We should start with the streets that [need them most].""",
wrong=["have the oldest trees ~ Those streets are already cool.", "are easiest to reach ~ Being easy to reach is never mentioned.", "use the most water ~ Water comes from leaves in the talk. It is not a reason to choose a street."],
why="Mill Street is hot, has no trees and has older residents. The logical choice is where the need is greatest."),

dict(title="Lost luggage", kind="Airport information", voice="af_bella", text="""
If your bag doesn't appear on the belt, please don't leave the airport.
I know you're tired, and you'd like to deal with it tomorrow from your hotel.
But the airline needs a report before you go through those doors, and without one, it's much harder to get any money back.
The desk is beside belt number six.
Bring your boarding pass, because the little sticker on the back of it has the number of your bag.
Most bags arrive on the next flight, and they'll be delivered to your address for free.
So in nine cases out of ten, you'll have your things [by the next day].""",
wrong=["at belt number six ~ That is where the desk is, not the bag.", "before your flight ~ The flight is already over.", "in another airport ~ The bag is delivered to your address.", "without any money ~ Money back is for bags that are lost."],
why="\"Most bags arrive on the next flight\" tells you it will be soon, and \"you'll have your things\" needs a time."),

dict(title="Why we forget names", kind="Psychology talk", voice="af_heart", text="""
You're at a party, someone tells you her name, and four seconds later it's gone.
Don't worry, your memory is fine.
The real problem is that you never put the name in there in the first place.
While she was saying it, you were thinking about your own name, or your handshake, or what you'd say next.
You heard it, but you weren't listening.
So here's a trick.
Use the name right away.
Say, nice to meet you, Hannah, and then ask Hannah a question.
It feels a little strange, but it forces you to do the one thing you weren't doing before, which is to [pay attention].""",
wrong=["tell her your name ~ You were already thinking about your own name.", "shake hands ~ The handshake was one of the things that distracted you.", "go to parties ~ The party is only the example."],
why="\"You heard it, but you weren't listening\" names the problem. The one thing you weren't doing is listening carefully."),

dict(title="Opening a second shop", kind="Business interview", voice="am_fenrir", text="""
Our first coffee shop was full every day, so after two years we thought, why not open another one?
We found a place downtown, we borrowed the money, and we were certain it would work.
What we hadn't understood was that customers came to the first shop because of us.
My wife knew everyone's order.
I knew the names of their dogs.
We couldn't be in two places at once, so the new shop had the same coffee and the same chairs, but it didn't have the same feeling.
We closed it after eleven months.
It was an expensive lesson, but I learned that bigger isn't always [better].""",
wrong=["cheaper ~ The cost was a problem, but the phrase is about whether growing is good.", "busier ~ How busy the shop was is not the lesson.", "downtown ~ This is only the location of the second shop.", "possible ~ It was possible. They did it, but it failed."],
why="\"Bigger isn't always better\" is a common saying, and it sums up a story about growing and failing."),

dict(title="A phone call to the clinic", kind="Voicemail", voice="af_bella", text="""
Hello, this message is for Mr. Alvarez.
It's Karen, calling from Dr. Singh's office.
You have an appointment with us this Friday at two fifteen, but I'm afraid the doctor has been called to the hospital that afternoon.
We can see you at the same time next Tuesday, or if you'd rather not wait, Dr. Park has an opening on Friday morning at ten.
She's new here, but she has your file.
We do need to know by tomorrow, because there are other patients on the waiting list.
So please give us a call back, and let us know which one [works for you].""",
wrong=["is on the list ~ Other patients are on the list.", "you called first ~ He did not call. She is calling him.", "has your file ~ Dr. Park has it already, so there is nothing to ask."],
why="She offers two times and asks him to choose. \"Which one works for you\" is the natural way to say it."),

dict(title="Old jeans, new walls", kind="Technology news", voice="am_michael", text="""
What happens to your old jeans when you throw them away?
In most cases, they end up in the ground, where they'll sit for years.
But a small company in Ontario has found another use for them.
They tear the cotton into tiny pieces, treat it so that it won't burn, and press it into thick blue sheets.
Builders put these sheets inside the walls of new houses, where they keep the heat in and the noise out.
It takes about five hundred pairs of jeans to do one home.
The sheets cost a little more than the usual material, but workers like them, because they don't need gloves or a mask to [handle them].""",
wrong=["wear them ~ These are no longer jeans. They are sheets for walls.", "burn them ~ They are treated so that they will not burn.", "wash them ~ Nobody washes building material here.", "sell them ~ Selling does not require gloves or a mask."],
why="Gloves and a mask are for touching a material safely, so the missing verb means to work with it by hand."),

dict(title="Taking better photos", kind="Hobby class", voice="bm_george", text="""
Students often come to my first class with a very expensive camera and very ordinary pictures.
They think that the next camera, or the next lens, will fix it.
So for the first month, I take the cameras away.
Everyone uses a phone.
We go out at seven in the morning, and again an hour before sunset, and we photograph the same boring street.
At noon it looks flat and grey, but early or late in the day, there are long shadows, and the walls turn gold.
By the end of the month, they've stopped talking about equipment.
They've finally understood that what makes a good photograph is [the light].""",
wrong=["the camera ~ He takes the cameras away to show that this is not the answer.", "the street ~ The street is the same all day and it is boring.", "the lens ~ Students believe this at the beginning."],
why="Same street, same phone, different time of day. Only the light changes."),

dict(title="Community pool closing", kind="Public meeting", voice="bf_emma", text="""
I'd like to say something about the plan to close the Hillcrest pool.
The report says that repairs would cost two million dollars, and that only two hundred people swim there each day.
Those numbers are correct.
But the report doesn't mention that it's the only pool on this side of the river.
Every child in our three schools learns to swim there.
The next closest one is fifty minutes away by bus, and most families simply won't make that trip.
We've already had two accidents on the river this year.
So when you add up what the pool costs, please also consider what it might cost us [to lose it].""",
wrong=["to repair it ~ The report already gives this number. She wants them to think about another cost.", "to swim there ~ The price of swimming is never mentioned.", "to take the bus ~ The bus ride is a detail. The main point is safety.", "to build it ~ The pool exists already."],
why="She compares the cost of the pool with the other cost, the danger if it closes."),

dict(title="The empty inbox", kind="Productivity talk", voice="am_fenrir", text="""
I used to answer every email within five minutes, and I was proud of it.
I thought it showed that I was a good employee.
Then one week I counted, and I was stopping my real work more than seventy times a day.
After each stop, it took me several minutes to remember where I was.
So I tried something that scared me.
I closed my email, and I opened it only three times a day, at nine, at noon, and at four.
I expected people to be angry.
Do you know how many complained?
Not one.
It turned out that almost nothing was [as urgent as I'd thought].""",
wrong=["sent before nine ~ The times are when he checks, not when people write.", "worth reading ~ He still reads his email. He only reads it later.", "finished on time ~ He got more work done, so this is the opposite."],
why="Nobody complained about waiting, so the emails were not really urgent."),

dict(title="Moving day advice", kind="Moving company video", voice="af_heart", text="""
After fifteen years in the moving business, I can tell you that the furniture is the easy part.
It's the small things that go wrong.
People pack for three weeks, they're careful with everything, and then on the first night they can't find a towel, or the coffee, or the charger for their phone.
It's all there, somewhere, in one of sixty brown boxes.
So take one box, and make it a different colour.
Put in whatever you'll need for the first twenty-four hours.
And don't let us load it on the truck with the rest.
Keep that box [with you].""",
wrong=["for next time ~ It is for the first day, not for another move.", "in the truck ~ She has just said not to put it on the truck.", "in the garage ~ A garage is never mentioned, and you need these things on the first night.", "empty ~ She has told you what to put in it."],
why="\"Don't let us load it on the truck\" leaves one place for it: in your own hands."),

dict(title="Learning to say no", kind="Career podcast", voice="af_bella", text="""
Early in my career, I said yes to everything.
Extra reports, weekend shifts, planning the office party, all of it.
I thought people would respect me for it, and that one day I'd be promoted.
What happened instead was that my own work became careless, because I never had enough time to do it properly.
And at my review, that's what my manager talked about.
She didn't mention the party.
She said something that I've never forgotten.
She told me that each time you say yes to something that doesn't matter, you're saying no to something [that does].""",
wrong=["that doesn't ~ The sentence needs a contrast, not a repetition.", "at the office ~ The place is not the contrast.", "you've forgotten ~ She remembers the words. Forgetting is not the point."],
why="The sentence balances yes and no, so it also balances \"doesn't matter\" with \"does (matter)\"."),

dict(title="Testing a new crossing", kind="Local news", voice="am_michael", text="""
The city has painted a new crossing at the corner of Fifth and Maple, and it's not like any other.
The white lines have been drawn so that, from a distance, they look like blocks floating above the road.
Drivers see something that seems solid, and without thinking, they slow down.
In the first month, average speeds fell from forty-six kilometres an hour to thirty-one.
City staff are pleased, but they're also being careful.
They point out that people who drive there every day will soon get used to it.
So the speed will be measured again in six months, to find out if the effect [has lasted].""",
wrong=["was painted ~ The lines were painted. An effect is not painted.", "is solid ~ The lines only look solid. This is another detail.", "was too expensive ~ Cost is never mentioned.", "has slowed the city down ~ It is the cars that slow down, and only at one corner."],
why="Drivers may \"get used to it\", so the second test checks whether the lower speed continues."),
]
