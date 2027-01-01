"""Describe Image: original pictures, drawn as SVG. points as in summary.py"""
import math
C = ['#14695a', '#d98a29', '#4a6fa5', '#b4483c', '#7a6a9b']
T = lambda x, y, t, a='middle', s=15, w='', c='#1a2725': f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" font-size="{s}"{f" font-weight={chr(34)}{w}{chr(34)}" if w else ""} fill="{c}">{t}</text>'
R = lambda x, y, w, h, f, r=0, st='none': f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r}" fill="{f}" stroke="{st}"/>'
L = lambda a, b, c, d, s='#bfcec9', w=1: f'<line x1="{a:.0f}" y1="{b:.0f}" x2="{c:.0f}" y2="{d:.0f}" stroke="{s}" stroke-width="{w}"/>'
svg = lambda title, body: f'<svg viewBox="0 0 640 420" xmlns="http://www.w3.org/2000/svg" font-family="Arial,Roboto,sans-serif" role="img">{R(0, 0, 640, 420, "#fff")}{T(320, 30, title, s=19, w="bold")}{body}</svg>'


def axes(top, step, unit):
    y = lambda v: 350 - v / top * 260
    return y, ''.join(L(70, y(v), 610, y(v)) + T(62, y(v) + 5, f'{v}{unit}', 'end', 13, c='#536661') for v in range(0, top + 1, step))


def bars(title, names, series, top, step, unit=''):
    y, b = axes(top, step, unit); g = 540 / len(names); k = len(series); w = g * .66 / k
    for i, n in enumerate(names):
        for j, (_, v) in enumerate(series):
            x = 70 + g * i + g * .17 + w * j; b += R(x, y(v[i]), w - 3, 350 - y(v[i]), C[j]) + T(x + w / 2 - 1, y(v[i]) - 6, f'{v[i]}{unit}', s=13)
        b += T(70 + g * (i + .5), 372, n)
    if k > 1: b += ''.join(R(200 + 150 * j, 390, 14, 14, C[j]) + T(220 + 150 * j, 402, s, 'start', 14) for j, (s, _) in enumerate(series))
    return svg(title, b)


def lines(title, names, series, top, step, unit=''):
    y, b = axes(top, step, unit); g = 430 / (len(names) - 1)
    for i, n in enumerate(names): b += T(90 + g * i, 372, n, s=14)
    for j, (s, v) in enumerate(series):
        b += '<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>' % (C[j], ' '.join(f'{90 + g * i:.0f},{y(x):.0f}' for i, x in enumerate(v)))
        b += ''.join(f'<circle cx="{90 + g * i:.0f}" cy="{y(x):.0f}" r="5" fill="{C[j]}"/>' for i, x in enumerate(v)) + T(530, y(v[-1]) + 5, s, 'start', 14, 'bold', C[j])
    return svg(title, b)


def pie(title, parts):
    b = ''; a = -math.pi / 2
    for i, (n, v) in enumerate(parts):
        e = a + v / 100 * 2 * math.pi; p = lambda t, r: (230 + r * math.cos(t), 225 + r * math.sin(t)); (x, y), (u, w) = p(a, 160), p(e, 160); m = p((a + e) / 2, 105)
        b += f'<path d="M230 225L{x:.1f} {y:.1f}A160 160 0 {int(v > 50)} 1 {u:.1f} {w:.1f}Z" fill="{C[i]}" stroke="#fff" stroke-width="2"/>' + T(m[0], m[1] + 6, f'{v}%', s=16, w='bold', c='#fff') + R(430, 110 + 42 * i, 18, 18, C[i]) + T(458, 125 + 42 * i, n, 'start', 16); a = e
    return svg(title, b)


def table(title, head, rows):
    w = 560 / len(head); b = R(40, 60, 560, 50, C[0]); h = 270 / len(rows)
    b += ''.join(T(40 + w * (i + .5), 91, x, s=16, w='bold', c='#fff') for i, x in enumerate(head))
    for j, r in enumerate(rows):
        b += R(40, 110 + h * j, 560, h, '#f2f6f4' if j % 2 else '#fff', st='#bfcec9') + ''.join(T(40 + w * (i + .5), 110 + h * (j + .5) + 5, x, s=16, w='' if i else 'bold') for i, x in enumerate(r))
    return svg(title, b)


def steps(title, names):
    b = ''; n = len(names); P = [(120, 130), (320, 130), (520, 130), (520, 300), (320, 300), (120, 300)][:n]
    b += '<defs><marker id="m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#536661"/></marker></defs>'
    A = [(198, 130, 242, 130), (398, 130, 442, 130), (520, 178, 520, 252), (442, 300, 398, 300), (242, 300, 198, 300), (120, 252, 120, 178)][:n]
    for i, ((x, y), t) in enumerate(zip(P, names)):
        b += R(x - 75, y - 45, 150, 90, '#dff1ec', 8, C[0]) + T(x, y - 18, i + 1, s=18, w='bold', c=C[0]) + ''.join(T(x, y + 6 + 20 * k, l, s=15) for k, l in enumerate(t.split('|')))
    return svg(title, b + ''.join(f'<line x1="{a}" y1="{c}" x2="{d}" y2="{e}" stroke="#536661" stroke-width="2.5" marker-end="url(#m)"/>' for a, c, d, e in A))


def box(x, y, w, h, t, f='#dff1ec'): return R(x, y, w, h, f, 3, '#536661') + ''.join(T(x + w / 2, y + h / 2 + 5 + 18 * (i - (len(t.split('|')) - 1) / 2), l, s=14) for i, l in enumerate(t.split('|')))
def tree(x, y): return R(x - 3, y, 6, 14, '#8a6242') + f'<circle cx="{x}" cy="{y - 8}" r="14" fill="#4f9a5f"/>'


town = R(0, 45, 640, 375, '#eef3e6') + '<path d="M0 330Q160 290 320 335T640 320V372Q480 395 320 380T0 378Z" fill="#9cc7e0"/>' + T(110, 348, 'Mill River', s=14) + R(0, 205, 640, 30, '#d4d4d0') + T(70, 225, 'Main Street', s=14) + R(300, 45, 30, 375, '#d4d4d0') + R(296, 318, 38, 70, '#b9a083') + T(372, 308, 'Bridge', s=14)
town += box(60, 80, 130, 90, 'School') + box(360, 90, 110, 90, 'Hospital', '#fbe6e4') + box(500, 90, 110, 90, 'Shopping|centre', '#fff3d1') + box(360, 250, 120, 40, 'Train station', '#dbe5f3') + R(40, 245, 220, 50, '#cfe5c4', 6) + T(120, 275, 'City park', s=14) + ''.join(tree(x, 272) for x in (190, 215, 240))
plan = R(40, 60, 560, 320, '#fff', 0, '#1a2725') + box(40, 60, 190, 130, 'Library') + box(230, 60, 160, 130, 'Computer|room', '#dbe5f3') + box(390, 60, 210, 130, 'Café', '#fff3d1') + box(40, 240, 260, 140, 'Sports hall', '#cfe5c4') + box(400, 240, 200, 140, 'Swimming|pool', '#9cc7e0') + T(190, 220, 'Corridor', s=14) + T(350, 330, 'Reception', s=14) + R(325, 374, 50, 12, '#b4483c') + T(350, 406, 'Entrance', s=14)
def street(x, new):
    b = R(x, 60, 290, 320, '#f2f6f4', 0, '#bfcec9') + T(x + 145, 88, '2025' if new else '2005', s=18, w='bold') + box(x + 15, 110, 75, 90, 'Shop', '#fff3d1') + box(x + 105, 110, 75, 90, 'Café' if new else 'Bank', '#fff3d1') + box(x + 195, 110, 80, 90, 'Apart-|ments' if new else 'Factory', '#dbe5f3' if new else '#d9d0cb')
    if new: return b + R(x, 220, 290, 110, '#e6d9bd') + T(x + 145, 318, 'Pedestrian zone', s=14) + ''.join(tree(x + d, 262) for d in (40, 110, 180, 250)) + R(x, 335, 290, 30, '#a9cdb0') + T(x + 145, 355, 'Cycle path', s=14)
    return b + R(x, 220, 290, 90, '#9a9a96') + T(x + 145, 245, 'Four-lane road', s=14, c='#fff') + ''.join(R(x + d, 262, 42, 20, c, 6) for d, c in ((20, '#b4483c'), (90, '#4a6fa5'), (160, '#fff'), (230, '#d98a29'))) + R(x, 320, 290, 45, '#c9c9c5') + T(x + 145, 347, 'Parking', s=14)


SETS = [
dict(title="How people travel to work", svg=bars('How people in Brookdale travel to work', ['Car', 'Bus', 'Train', 'Bicycle', 'On foot'], [('', [46, 24, 14, 10, 6])], 50, 10, '%'),
 points=["You say what it shows|work|travel|transport|commut", "The car is the most common|car|drive", "The bus comes second|bus", "The smallest group|foot|walk|six", "You give a conclusion|overall|conclusion|in general|in short|half|most people"],
 model="This bar chart shows how people in Brookdale travel to work. The most common way is by car, at forty-six percent. The bus is second, at twenty-four percent, followed by the train at fourteen percent. Cycling and walking are less popular, and only six percent go on foot. Overall, almost half of the people drive, while few choose an active way of travelling."),
dict(title="Library visitors", svg=lines('Use of the city library, in thousands', ['2020', '2021', '2022', '2023', '2024', '2025'], [('Visits', [80, 74, 66, 60, 55, 52]), ('E-books', [12, 20, 31, 42, 53, 64])], 100, 20),
 points=["You say what it shows|library", "Visits fell|visit", "E-books rose|e-book|ebook|electronic|digital", "You give numbers|eighty|80|sixty|64|fifty|52|twelve|12", "The lines cross or you conclude|overall|cross|more than|overtook|higher|conclusion"],
 model="This line graph shows how the city library was used between 2020 and 2025. Visits fell steadily from eighty thousand to fifty-two thousand. In contrast, the number of e-books borrowed rose sharply from twelve thousand to sixty-four thousand. The two lines crossed after 2024. Overall, people still use the library, but more and more of them do so from home."),
dict(title="Where the money goes", svg=pie('Monthly spending of an average family', [('Housing', 38), ('Food', 22), ('Transport', 17), ('Free time', 13), ('Other', 10)]),
 points=["You say what it shows|spend|money|family|budget", "Housing is the largest|housing|rent|home", "Food is second|food", "You mention a smaller part|transport|free time|leisure|other", "You give a conclusion|overall|conclusion|together|more than half|sixty|in short"],
 model="This pie chart shows how an average family spends its money each month. Housing is the largest part, at thirty-eight percent. Food is second, at twenty-two percent, and transport takes seventeen percent. Free time accounts for thirteen percent, and the remaining ten percent goes to other things. Overall, housing and food together make up more than half of the budget."),
dict(title="Coffee and tea", svg=bars('Drinks sold per day at the Station Café', ['Spring', 'Summer', 'Autumn', 'Winter'], [('Coffee', [180, 120, 210, 260]), ('Iced tea', [90, 230, 80, 30])], 300, 50),
 points=["You say what it shows|drink|café|cafe|sold|sale", "Coffee is highest in winter|winter", "Iced tea is highest in summer|summer", "You give numbers|hundred|260|230|sixty|thirty", "You give a conclusion|overall|weather|season|opposite|conclusion"],
 model="This bar chart compares the sales of coffee and iced tea at the Station Café in four seasons. Coffee is most popular in winter, with two hundred and sixty cups a day, and least popular in summer. Iced tea shows the opposite pattern. It reaches two hundred and thirty in summer but only thirty in winter. Overall, sales clearly depend on the weather."),
dict(title="How paper is recycled", svg=steps('How paper is recycled', ['Paper is|collected', 'It is sorted|by type', 'It is mixed|with water', 'Ink is|removed', 'It is pressed|and dried', 'New paper|is sold']),
 points=["You say what it shows|recycl|process|paper", "The first step: collecting|collect", "The middle: water or ink|water|ink|mix", "The end: pressed, dried, sold|press|dri|sold|new paper", "You use order words or say that it repeats|first|then|next|after|finally|again|cycle"],
 model="This diagram shows how paper is recycled in six steps. First, old paper is collected and sorted by type. Next, it is mixed with water, and the ink is removed. After that, the material is pressed and dried. Finally, the new paper is sold, and when it has been used, the process starts again. Overall, the picture shows that paper can be used many times."),
dict(title="Gym membership", svg=table('Membership at the Riverside Gym', ['', 'Basic', 'Standard', 'Premium'], [['Price per month', '$25', '$40', '$65'], ['Gym', 'Yes', 'Yes', 'Yes'], ['Classes', 'No', '4 a month', 'Unlimited'], ['Swimming pool', 'No', 'Yes', 'Yes'], ['Personal trainer', 'No', 'No', 'Once a month']]),
 points=["You say what it shows|gym|member", "The cheapest option|basic|twenty-five|25|cheap", "The middle option|standard|forty|40|pool|four", "The most expensive option|premium|sixty-five|65|trainer|unlimited", "You compare or conclude|overall|depend|conclusion|more you pay|expensive|difference"],
 model="This table compares three types of membership at the Riverside Gym. The basic membership costs twenty-five dollars a month and includes only the gym. The standard one costs forty dollars and adds the pool and four classes. The premium membership is the most expensive, at sixty-five dollars, but it includes unlimited classes and a personal trainer. Overall, the more you pay, the more services you get."),
dict(title="Map of a town", svg=svg('Map of Milltown', town),
 points=["You say what it shows|map|town|milltown", "The buildings in the north|school|hospital|shopping", "The river or the bridge|river|bridge", "The park or the station|park|station", "You say where things are|north|south|next to|beside|left|right|across|between|near|east|west"],
 model="This map shows the centre of Milltown. Main Street runs from west to east. North of it, there is a school on the left, and a hospital and a shopping centre on the right. South of the street, you can see the city park and, across the road, the train station. A river flows through the south of the town, and there is one bridge. Overall, all the important places are close together."),
dict(title="Plan of a community centre", svg=svg('Ground floor of the community centre', plan),
 points=["You say what it shows|plan|centre|center|floor", "The entrance or reception|entrance|reception", "The sports rooms|sport|pool|swim", "The quiet rooms or the café|library|computer|café|cafe", "You say where things are|left|right|north|south|next to|behind|top|opposite|between|corridor"],
 model="This plan shows the ground floor of a community centre. When you come in through the entrance, you reach the reception. The sports hall is on the left, and the swimming pool is on the right. Across the corridor, there is a library, a computer room, and a café. The sports hall is the largest room. Overall, the building offers something for both active and quiet visitors."),
dict(title="Rain and temperature", svg=lines('Weather in Port Alden: rain in cm, temperature in °C', ['Jan', 'Mar', 'May', 'Jul', 'Sep', 'Nov'], [('Rain', [20, 15, 8, 4, 9, 22]), ('Temperature', [4, 8, 14, 21, 16, 7])], 25, 5),
 points=["You say what it shows|weather|rain|temperature|climate", "The temperature is highest in July|july|summer|twenty-one|21", "Rain is lowest in July|least|lowest|dry|four", "Winter is wet and cold|winter|november|january|wet", "You give a conclusion|overall|opposite|conclusion|while|best time"],
 model="This graph shows the rain and the temperature in Port Alden during one year. The temperature rises from four degrees in January to twenty-one degrees in July and then falls again. Rain follows the opposite pattern. It is lowest in July, at four centimetres, and highest in November, at twenty-two. Overall, summers are warm and dry, while winters are cold and wet."),
dict(title="A street then and now", svg=svg('Harbour Street in 2005 and 2025', street(20, 0) + street(330, 1)),
 points=["You say what it shows|street|harbour|harbor|picture|compare", "How it was in 2005|2005|road|four|traffic|parking|cars|factory", "How it is in 2025|2025|pedestrian|tree|cycle|bike|now", "One building changed|bank|café|cafe|apartment|factory", "You give a conclusion|overall|greener|quieter|conclusion|pleasant|better"],
 model="These pictures compare Harbour Street in 2005 and 2025. In 2005, there was a busy road with four lanes and a parking area. There was also a bank and a factory. By 2025, the road had been replaced by a pedestrian zone with trees and a cycle path. The bank has become a café, and the factory has been turned into apartments. Overall, the street is now greener and quieter."),
]
