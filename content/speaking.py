# Part 1, speaking. All texts are original.
# Read Aloud: title | up to 60 words
READ = """
The farmers' market | The farmers' market opens every Saturday morning from May until October. Visitors can buy fresh vegetables, homemade bread, and local honey directly from the people who produce them. Parking is free, but the lot fills up quickly, so many regular customers prefer to walk or cycle.
Sleep and screens | Many people look at their phones just before going to bed. The bright light from the screen tells the brain that it is still daytime, which makes it harder to fall asleep. Doctors suggest putting all devices away at least one hour before you plan to sleep.
Moving day | Moving to a new apartment is easier when you plan ahead. Start packing the things you rarely use about three weeks before the move. Label every box with the room it belongs to, and keep important documents, medicine, and a change of clothes in a separate bag.
The city's trees | Trees do much more than make a street look attractive. They cool the air in summer, reduce noise from traffic, and give birds a place to live. For these reasons, the city plans to plant two thousand new trees along its busiest roads over the next five years.
Learning to cook | You do not need expensive equipment to become a good cook. A sharp knife, a heavy pan, and a little patience are enough to begin. Choose three simple recipes, prepare them every week, and change one ingredient each time until you feel confident.
Volunteer drivers | The community centre is looking for volunteer drivers to take older residents to medical appointments. Drivers need a valid licence, a reliable car, and a few free hours each week. The centre pays for fuel and offers a short training session on the first Tuesday of every month.
Winter tires | Winter tires are made from a softer type of rubber that stays flexible in cold weather. This helps a car stop more quickly on snow and ice. Mechanics recommend changing your tires when the temperature regularly drops below seven degrees, even if there is no snow yet.
A quieter office | Open offices were designed to encourage conversation, but many employees find them distracting. Some companies have responded by creating quiet rooms where phones are not allowed. Others ask their staff to agree on certain hours of the day when meetings and casual chats should be avoided.
The ferry schedule | Starting next month, the ferry will leave every forty minutes instead of once an hour. The company hopes that the new schedule will shorten the long lines that form on summer weekends. Passengers who already have tickets do not need to change their reservations.
Repair cafés | At a repair café, neighbours bring broken lamps, bicycles, and toasters, and volunteers help to fix them. Nobody pays for the work, although small donations are welcome. Organizers say that the events save money, reduce waste, and give people a good reason to talk to one another.
Drinking water | Most of the world's fresh water is frozen in ice or hidden deep underground. Only a small amount flows through rivers and lakes, where we can reach it easily. That is why protecting these sources from pollution matters to everyone, not only to people who live nearby.
First job interviews | Before a job interview, read about the company and think of two or three questions to ask. Arrive ten minutes early, switch off your phone, and greet everyone politely. Afterwards, send a short message to thank the interviewer for the time they spent with you.
The night sky | On a clear night in the countryside, you can see thousands of stars without a telescope. In large cities, however, street lights make the sky so bright that only a few remain visible. Some towns now use lamps that point downwards, which saves electricity and brings the stars back.
Library cards | A library card gives you access to far more than books. Members can borrow films, musical instruments, and even garden tools, or book a free meeting room. If you have recently moved to the area, bring an envelope with your new address and a piece of identification.
Coffee prices | The price of coffee has risen sharply this year because of poor weather in several growing regions. Small cafés are affected the most, since they cannot buy beans in large quantities. Some owners have raised their prices, while others have decided to reduce their opening hours.
Walking meetings | Instead of sitting around a table, some managers now hold their meetings outdoors while walking. They say that people feel more relaxed, speak more openly, and come up with better ideas. The method works best with two or three people and a clear question to discuss.
Returning a purchase | Items can be returned within thirty days if they have not been used. Please bring the original receipt and the card you paid with. Clothing must still have its labels attached. Refunds usually appear in your account within five working days, depending on your bank.
Learning a language | Adults often believe they are too old to learn a new language, but research does not support this idea. Although children may pick up an accent more easily, adults understand grammar faster and study with greater purpose. Regular practice is more important than age.
"""

# Repeat Sentence: 3 to 9 seconds
REPEAT = """
The pharmacy closes early on Sundays.
Could you tell me where the nearest bus stop is?
Your appointment has been moved to next Wednesday.
Please remember to bring your identification with you.
The new restaurant downtown is always full on weekends.
I would like to speak to someone about my electricity bill.
All passengers should have their tickets ready for inspection.
We are expecting heavy rain in the northern part of the province.
The training session will be held in the main conference room.
She has been working for the same company for twelve years.
Students can borrow up to ten books at the same time.
The swimming pool will be closed for repairs until the end of March.
If you have any questions, please contact the front desk.
My neighbour kindly offered to water the plants while we were away.
The manager asked everyone to arrive fifteen minutes early tomorrow.
There is a discount for customers who order before Friday.
It took us almost three hours to get through the traffic.
You should never leave your luggage unattended at the airport.
The doctor recommended drinking more water and getting enough sleep.
Our flight was delayed because of the thick fog this morning.
Applications must be submitted online by the last day of the month.
The bakery on the corner sells the best bread in town.
He forgot his umbrella on the train and got completely wet.
The city is planning to build two hundred affordable homes.
Would it be possible to change my reservation to a later date?
The children spent the whole afternoon playing in the park.
Please turn off the lights and lock the door when you leave.
The library offers free English classes on Tuesday evenings.
I have already paid for the tickets, so you don't need to worry.
The price includes breakfast, a guided tour, and entrance to the museum.
Most of our staff prefer to work from home two days a week.
The elevator is out of order, so you will have to take the stairs.
We apologize for the delay and thank you for your patience.
The recipe calls for two cups of flour and a teaspoon of salt.
Several roads were closed after the storm damaged the power lines.
Parents are invited to meet the teachers after the concert.
"""

# Answer Short Question: question | accepted answers, separated by /
SHORT = """
What do you call the person who flies an airplane? | pilot / captain
Which meal do people usually eat in the morning? | breakfast
What do you use to open a locked door? | key
How many days are there in two weeks? | fourteen / 14
Where would you go to borrow a book for free? | library
What is the opposite of expensive? | cheap / inexpensive / affordable
Which season comes after summer? | fall / autumn
What do we call a doctor who takes care of your teeth? | dentist
What do you need to hold over your head when it rains? | umbrella
If a shop sells bread and cakes, what is it called? | bakery / baker
What frozen water falls from the sky in winter? | snow
Which piece of paper proves that you paid for something in a store? | receipt
What do you call your mother's sister? | aunt / auntie
Which month comes after December? | january
What vehicle takes sick people to the hospital in an emergency? | ambulance
Which part of the body do you use to smell? | nose
What document do you need to travel to another country? | passport
Where do airplanes take off and land? | airport / runway
What do you call the person who serves food in a restaurant? | waiter / waitress / server
Which is heavier, a kilogram or a gram? | kilogram / kilo
What machine do you use to wash dirty clothes? | washing machine / washer
If today is Friday, what day will it be the day after tomorrow? | sunday
What do we call the money you pay every month to live in someone else's apartment? | rent
Which room in a house is used for cooking? | kitchen
"""

# Respond to a Situation: text up to 60 words, heard and read. points as in summary.py
SITUATIONS = [
dict(title="A noisy neighbour", voice="af_heart", text="You live in an apartment building. Your upstairs neighbour has been playing loud music late at night, and you have to get up early for work. You meet the neighbour in the hallway. What do you say?",
points=["You are friendly and introduce the topic|hi|hello|excuse|sorry to|neighbour|neighbor|live below|downstairs", "You explain the noise problem|music|noise|loud|hear", "You say why it matters|work|sleep|early|wake|tired", "You ask for a solution|could you|would you|turn it down|lower|quiet|headphone|after ten"],
model="Hi there, I'm Sam from the apartment below yours. I hope you don't mind me mentioning this, but I can hear your music quite clearly late at night. I have to get up at five for work, so I haven't been sleeping well. Would you mind turning it down after ten, or maybe using headphones? I'd really appreciate it. Thanks for understanding."),
dict(title="Late for a deadline", voice="am_michael", text="You promised your manager a report by this afternoon. One of your colleagues is sick, and you are still missing some important numbers. You need more time. You call your manager. What do you say?",
points=["You say what you are calling about|report", "You apologize or admit the delay|sorry|apologi|late|delay|not ready|won't be", "You give the reason|sick|ill|number|figure|missing|colleague", "You suggest a new time|tomorrow|morning|noon|more time|extra|end of the day|monday"],
model="Hello Maria, I'm calling about the report that's due this afternoon. I'm sorry, but it won't be ready in time. Daniel is sick today, and he has the sales numbers that I still need. I've finished everything else. Would it be all right if I sent it tomorrow by noon? If you need something today, I can send you the draft right now."),
dict(title="The wrong order", voice="bf_emma", text="You ordered a blue winter jacket online, size medium. When the package arrives, you find a red jacket in size small. You are leaving on a trip next week and need the jacket. You call the store. What do you say?",
points=["You say what you ordered|order|jacket|blue|medium", "You explain what is wrong|wrong|red|small|instead", "You mention the trip|trip|travel|leav|next week", "You ask for an exchange or a refund|exchange|send|replace|refund|deliver|right one"],
model="Hello, I'm calling about an order I received today. I ordered a blue winter jacket in size medium, but you sent me a red one in size small. I'm leaving on a trip next week, so I need the right jacket quickly. Could you please send the correct one by express delivery? I can return the other one today. My order number is four two seven one."),
dict(title="A classmate's invitation", voice="af_bella", text="A classmate has invited you to her birthday dinner on Saturday evening. You would like to go, but your parents are visiting from another city that day. You want to keep a good relationship. What do you say to your classmate?",
points=["You thank her for the invitation|thank|invit|kind|lovely", "You say you can't come|can't|cannot|unfortunately|sorry|not be able|won't", "You give the reason|parent|visit|family", "You offer something else|another|instead|coffee|lunch|next week|celebrate|sunday"],
model="Thank you so much for inviting me to your birthday dinner. It sounds wonderful, and I'd love to be there. Unfortunately, my parents are visiting from Calgary on Saturday, and I haven't seen them since summer. I'm really sorry to miss it. Could I take you out for lunch next week to celebrate instead? I hope you have a fantastic evening."),
dict(title="The gym membership", voice="am_fenrir", text="You joined a gym three months ago. You have hurt your knee, and your doctor told you not to exercise for two months. You do not want to pay for that time. You speak to the person at the front desk. What do you say?",
points=["You say you are a member|member|joined|join", "You explain the injury|knee|hurt|injur|doctor", "You say how long|two month|2 month|eight week", "You ask to stop the payments for a while|pause|freeze|hold|stop|suspend|not pay|without paying"],
model="Hi, I've been a member here for about three months. Unfortunately, I've hurt my knee, and my doctor says I can't exercise for the next two months. I don't want to cancel, because I really like the gym. Would it be possible to pause my membership until March, so that I don't pay while I can't come? I can bring a note from my doctor if you need one."),
dict(title="A new colleague", voice="af_heart", text="A new colleague is starting today in your department. He looks nervous and does not know anyone. Your manager has asked you to help him on his first day. What do you say to him?",
points=["You welcome him and introduce yourself|welcome|my name|i'm|nice to meet|hello|hi", "You offer to show him around|show|around|tour|introduce|kitchen|desk", "You offer help with questions|question|ask|help", "You invite him to lunch or coffee|lunch|coffee|join"],
model="Hi, you must be Karim. Welcome to the team! My name is Lena, and I work at the desk beside yours. Don't worry, everyone feels a bit lost on the first day. I'll show you around the office this morning and introduce you to the others. If you have any questions, just ask me. And some of us have lunch together at noon, so please join us."),
dict(title="A lost bag", voice="bm_george", text="You left your backpack on a city bus this morning. It is dark green, and it has your laptop and a notebook inside. You call the lost and found office. What do you say?",
points=["You say what you lost and where|backpack|bag|lost|left", "You give the time or the bus|bus|morning|number|route|eight|nine", "You describe the bag|green|laptop|notebook|dark", "You ask what to do next|could you|can you|call me|check|found|pick"],
model="Good afternoon. I left my backpack on a bus this morning, and I'm hoping someone has handed it in. It was the number twelve bus, at around half past eight, going downtown. The bag is dark green, and there's a laptop and a black notebook inside. Could you check whether you have it? If not, may I leave my phone number, so you can call me if it turns up?"),
dict(title="Advice for a friend", voice="am_michael", text="Your friend wants to improve his English quickly because he has a job interview in two months. He only studies grammar books at home and never speaks to anyone. He asks you for advice. What do you say?",
points=["You react to his situation|interview|great|understand|two months|good", "You say speaking matters|speak|talk|conversation|practi", "You suggest something concrete|group|class|partner|podcast|library|record|volunteer", "You encourage him or offer help|help|can do|don't worry|together|confident|luck"],
model="Two months is enough time to make real progress, but I think you should change the way you study. Grammar books are useful, but you need to speak every day. The library has a free conversation group on Tuesdays, so why don't you join it? You could also record yourself answering common interview questions. If you like, we can practise together on weekends. You can do it."),
]
