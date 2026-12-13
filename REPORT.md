# gialos – Review report and version 2 (V2)

**Team**: Ομάδα Χρηστών 50
- Πάρης Σαλονικιός, ΑΜ: 3230179
- Μιλτιάδης Ξεζωνάκης, ΑΜ: 3230145

This report documents the feedback we collected from the teams that reviewed the
first version (V1) of our interactive prototype. It then describes the changes
we made for the second version (V2), why we made them, and which suggestions we
decided not to follow and why.

---

## 1. How the review was done

We sent each reviewer team an email with:
- a link to the prototype, which runs in the browser with nothing to install:
  <https://mil-x89.github.io/na-project/>
- a short description of the goal of the app: recommending a beach based on
  (a) the user's preferences, (b) the weather and (c) the quality/clarity of
  the water;
- four questions, and an invitation to add anything else they found useful.

**The questions** (originally in Greek):

1. How easily did you understand what the app does?
2. Was it easy to answer the questions and reach the beach recommendation? Did
   anything confuse you?
3. Did you understand what the "Water clarity" forecast means (e.g. 87/100 –
   Excellent)? Would you use it to choose a beach?
4. What would you change or add so that you would use the app on your holidays?

Five teams replied. Their answers were in Greek. We translated them into
English below, keeping their meaning as close as possible to the original.

---

## 2. Feedback from each team

### Team 1

| Question | Answer |
|---|---|
| 1. Understanding the app | Very easy. |
| 2. Questions and recommendation | Yes, it was easy to answer the questions because they are direct and to the point. |
| 3. Water clarity | Realistically they did not know how much this measure helps or how someone would judge it. They think it needs a different name and scale, e.g. the water is blue / crystal clear / green, etc. |
| 4. What to change or add | Since the app will not be only for this island (it is limited because it is a mockup), the data shown is enough. They would add information to the free (unorganized) beaches, such as **whether there are trees for shade or you need to bring an umbrella**, and similar information for the other beaches. **Favourite beaches.** Maybe **how crowded** a beach is. |

### Team 2

| Question | Answer |
|---|---|
| 1. Understanding the app | Understood quite easily what the app does and what it aims for. |
| 2. Questions and recommendation | The questions were easy, and reaching the final beach recommendation was easy, with nothing confusing. |
| 3. Water clarity | Understood exactly what the water clarity forecast means. It would be useful to know it, to have a picture of the beach before visiting. |
| 4. What to change or add | A little **extra information for each beach** when the final recommendation is shown, e.g. **whether parking is easy**. They would also like to see, **at the start, which are the 2–3 best / most popular beaches** that everyone goes to and are worth visiting, before answering the questions. |

### Team 3

| Topic | Answer |
|---|---|
| General | As an idea it is very nice, but a bit restrictive, as it is focused on only one island, Thassos. |
| Understanding the app | The start page is quite satisfying and you understand what the app is about. The questions are well targeted to what it shows; these are the criteria people usually look at when choosing a beach. |
| Results | The results are **not realistic**: it said tomorrow the weather in Thassos would be good, which is not correct, but they assume this is because it is a mockup and will be fixed. |
| "When are you going?" | It would be good to have the option of **more days, not only 2**, because one may leave later. They understand it is probably because of the weather forecast, but it could still work. |
| Water clarity | They understood the forecast and found it quite a smart answer; they would use it. |
| What to add | The option for the app to cover **more islands**, e.g. not all islands but the Cyclades or the Ionian islands. It is nice that it gives only one option, but it **could give more**, since the island has many beaches that meet the same criteria. A **page with all the beaches of Thassos** and some information for each would be very useful, so the user can see other options for other days. |

### Team 4

| Question | Answer |
|---|---|
| Understanding the app | Very easy. From the first screen you understand it finds you a beach on Thassos based on the weather and the water. |
| Getting started | Pressed "Get started" to answer the 4 questions. |
| Questions and recommendation | Very easy; simple and clean. Did not get stuck anywhere. |
| What to change or add | A **filter for whether the beach has a beach bar**. Show **2–3 alternative beaches** besides the one, and a **map with directions** to get there. |

### Team 5

| Question | Answer |
|---|---|
| 1. Understanding the app | Very easily and immediately. From the first screen ("Find your perfect beach on Thassos") it is clear that the app suggests the ideal beach on Thassos through 4 quick questions, combining your preferences with the forecast of weather, wind and water clarity. |
| 2. Questions and recommendation | Extremely quick and simple. The 4 questions (when you go, sand or pebbles, quiet or organized, wind tolerance) are short and clear. Nothing was difficult up to the result (Pachys). They really liked the **"Why it's your match"** card, the short **"About"** description of the beach, and seeing their pick **pinned directly on the map**. |
| 3. Water clarity | Yes. The 0–100 score (e.g. 88/100 – Excellent), combined with the 3-day analysis (which also shows Beaufort/wind direction and temperature) and the color indicators on the map (Excellent, Good, Moderate, Poor), is completely understandable. They would certainly use it, especially on an island like Thassos where, depending on the wind direction, the water on each side of the island is affected, so it helps you know in advance where the sea will be clear and calm. |
| 4. What to change or add | **Alternative suggestions (e.g. Top 3):** besides the "Top match", show 2–3 other high-scoring beaches based on the answers, in case they want options without searching one by one on the map. **Practical access and navigation information:** a **"Directions" button** (opening Google Maps) on the beach card, the **distance/driving time from their location**, and information about **parking, natural shade** and **whether the road is paved or a dirt road**. **More destinations:** extend beyond Thassos to other islands/areas of Greece. |

---

## 3. Summary of the feedback

**What worked well (kept as is in V2):**
- All five teams understood what the app does from the first screen.
- All teams found the questions short, clear and easy, and nobody got stuck on
  the way to the recommendation.
- Four of five teams understood the water clarity forecast and said they would
  use it. Team 5 pointed out that it is especially useful on Thassos, where the
  wind direction affects each side of the island differently, which is exactly
  the idea behind the feature.
- The "Why it's your match" card, the beach description and the match on the
  map were mentioned positively.

**Suggestions, and how many teams made each one:**

| Suggestion | Teams | Decision |
|---|---|---|
| Show 2–3 alternative beaches, not only one | 3, 4, 5 | ✅ Implemented |
| Practical info per beach (parking, shade/umbrella, road, crowds) | 1, 2, 5 | ✅ Implemented |
| Directions / open the beach in Google Maps | 4, 5 | ✅ Implemented |
| Page with all the beaches and info for each | 3 | ✅ Implemented |
| Favourite beaches | 1 | ✅ Implemented |
| Beach bar filter | 4 | ✅ Implemented |
| Show the most popular beaches before the questions | 2 | ✅ Implemented |
| Cover more islands / areas of Greece | 1, 3, 5 | ❌ Not followed (see 5.1) |
| Different name and scale for water clarity (blue / crystal / green) | 1 | ❌ Not followed (see 5.2) |
| More departure days | 3 | ❌ Not followed (see 5.3) |
| Distance / driving time from the user's location | 5 | ❌ Not followed (see 5.4) |
| Results not realistic (forecast did not match the real weather) | 3 | ❌ No change (see 5.5) |

---

## 4. Changes made in V2

### 4.1 Top 3: a top match plus 2 alternatives
**Feedback:** Teams 3, 4 and 5. "It could give more, since the island has many
beaches that meet the same criteria" (Team 3); "show 2–3 alternative beaches"
(Team 4); "in case I want options without searching one by one on the map"
(Team 5).

**Change:** the result screen still opens with one clear **top match**, with
its "Why it's your match" card and the conditions for the chosen day. Below it,
a new **"Other good options"** section shows the next 2 beaches in the ranking.
Each one shows a photo, the beach type, its water clarity and its wind for that
day, and opens the beach page when tapped. The beach page and the beaches list
label them as *Top match* or *Alternative*.

**Why:** this was the most requested change. Keeping one clear winner at the
top keeps the result simple, which Teams 4 and 5 liked. The alternatives give
users a choice if, for example, the top match is too far away or they have
already been there. It also shows the recommender more clearly as a
**ranking** of beaches, which is how the real system will work.

### 4.2 "Good to know" card with practical information
**Feedback:** Team 1 (shade from trees or bring an umbrella; how crowded),
Team 2 (easy parking), Team 5 (parking, natural shade, paved or dirt road).

**Change:** every beach page has a new **"Good to know"** card with six items:
- **Parking:** easy / limited / no parking nearby
- **Shade:** natural shade from trees / a little shade / no shade, bring an
  umbrella
- **Sunbeds and umbrellas:** available to rent / none, bring your own
- **Beach bar:** yes / no
- **Road:** paved all the way / dirt road at the end
- **Crowds:** usually busy / moderately busy / usually quiet

**Why:** three teams asked for practical information. It answers the questions
people actually ask before going to a beach ("Can I park?", "Do I need an
umbrella?"). It is shown in short, plain phrases, so the page stays easy to
scan. Like the rest of the prototype, this information is simulated.

### 4.3 Directions button
**Feedback:** Team 4 ("a map with directions to get there") and Team 5 (a
"Directions" button opening Google Maps).

**Change:** a **Directions** button on every beach page opens Google Maps with
the beach as the destination. Google Maps then gives the route and driving time
from where the user is.

**Why:** it is the quickest way to give real, reliable directions. Building our
own navigation would duplicate what Google Maps already does well. It also
covers most of Team 5's request for distance and driving time (see 5.4).

### 4.4 "Beaches" tab: all beaches in one list
**Feedback:** Team 3 ("a page with all the beaches of Thassos and some
information for each, so the user can see other options for other days").

**Change:** a new **Beaches** tab in the bottom navigation bar (*Your beach* ·
*Beaches* · *Map*). It lists every beach with its photo, type, and water clarity
and wind for the chosen day. Tapping a beach opens its full page with the
3-day forecast and the "Good to know" card.

**Why:** the map is good for seeing *where* the beaches are, but a list is
easier for comparing them. It also lets users browse beaches without answering
the questions again.

### 4.5 Favourite beaches
**Feedback:** Team 1 ("favourite beaches").

**Change:** a **heart** button on the photo of every beach page (and on the
top match) saves the beach as a favourite. The Beaches tab has a
**"Favourites"** filter that shows only saved beaches, and favourites show a
heart in the list.

**Why:** it is a small addition that fits naturally into the new Beaches tab.
It lets users keep a short list of beaches they like and check their forecast
quickly every day of their holiday. In the prototype, favourites are kept while
the app is open.

### 4.6 Beach bar question
**Feedback:** Team 4 ("a filter for whether the beach has a beach bar").

**Change:** a fifth question, **"Want a beach bar?"** (yes / no / doesn't
matter), was added to the questions. The answer is used in the ranking, and
when it matches, "Beach bar" or "No beach bar" appears in the "Why it's your
match" tags.

**Why:** we made it a question rather than a separate filter, so that it works
like the other preferences: it **affects the recommendation** instead of hiding
beaches. Some people want a beach bar and others specifically want to avoid
one. It also gives the recommender one more meaningful input. All teams found
the four questions quick, so adding one more short question keeps the flow
easy.

### 4.7 Popular beaches on the welcome screen
**Feedback:** Team 2 ("at the start, which are the 2–3 best / most popular
beaches that everyone goes to").

**Change:** the welcome screen now shows a **"Popular on Thassos"** row with
the three most popular beaches. Tapping one opens its page directly; the back
button returns to the welcome screen.

**Why:** first-time visitors often want to know the famous beaches. This gives
them a quick start before (or instead of) answering the questions, without
changing the main flow.

### 4.8 Smaller updates
- The welcome text now says *5 quick questions* and *your top pick plus 2
  alternatives*.
- The README was updated to describe V2.

---

## 5. Suggestions we did not follow

### 5.1 More islands and areas of Greece (Teams 1, 3, 5)
We agree that this is the natural next step for the app, and we noted it as
future work. We did not do it in V2 because:
- The water clarity forecast depends on **each beach's own data**: its usual
  clarity (historical and satellite data) and which way it faces relative to
  the wind. Adding an area means collecting and checking this data for every
  beach there.
- Thassos is a good **test case**: it has many beaches facing in every
  direction, so the same wind affects each side differently. If the idea works
  well for one island, it can then be repeated for others.
- Team 1 itself noted that the data shown is enough for a mockup limited to one
  island.

### 5.2 A different name and scale for water clarity (Team 1)
Team 1 suggested describing the water as e.g. blue / crystal clear / green
instead of a score. We kept the **0–100 score with a level** (Excellent / Good /
Moderate / Poor) because:
- The other four teams understood it and said they would use it. Team 5
  described the score, the 3-day view and the colored map pins as "completely
  understandable".
- A score makes beaches and days **easy to compare** (e.g. 88 vs 71), which a
  color name does not.
- The forecast already has a visual scale: each level has its own color, used
  in the forecast and in the map pins.

### 5.3 More departure days (Team 3)
The app offers today, tomorrow and in 2 days, because the forecast covers
**3 days**. Wind forecasts, and therefore water clarity forecasts, become much
less reliable further ahead. A recommendation for a day a week away would look
precise but could easily be wrong. Team 3 also guessed that this limit comes
from the weather forecast. Users can still check the beaches again closer to
their day.

### 5.4 Distance and driving time from the user's location (Team 5)
Showing distance inside the app would require the user's **location**, which
means asking for location permission. The new **Directions** button (4.3)
already gives the route and driving time in Google Maps, from wherever the user
is, without the app needing their location. If later versions use location, the
distance could also be shown in the list.

### 5.5 "Results are not realistic" (Team 3)
Team 3 noticed that the forecast for "tomorrow" did not match the real weather
on Thassos. This is expected: in the prototype **all forecasts are simulated**,
as stated in the app ("Mockup: all data shown is simulated"). Team 3 also
assumed this. Real weather and water clarity forecasts will come with the
prediction system in the next phase of the project, so no change was made in
V2.

---

## 6. Summary of V2

| Area | V1 | V2 |
|---|---|---|
| Recommendation | One beach | Top match + 2 alternatives |
| Questions | 4 | 5 (new: beach bar) |
| Welcome screen | Introduction | Introduction + popular beaches |
| Beach page | Description, 3-day forecast | + "Good to know" card, Directions button, favourite heart |
| Navigation | Your beach · Map | Your beach · Beaches · Map |
| Favourites | – | Save beaches, filter in the Beaches tab |

The updated prototype is available at <https://mil-x89.github.io/na-project/>
and in the GitHub repository.
