# Base model vs. assistant – SmolLM2-135M

Tool: SLM Model Evaluation Hub (https://stanley-00-slm-testing.hf.space/), Use GPU unticked, default parameters.
Date: 27 November 2026

---

## A) Base model – `HuggingFaceTB/SmolLM2-135M`, Completion mode

### Prompt: `What is 2+2?`

**Attempt 1** (Speed: 49.86 tokens/sec, CPU)
> What is 2+2? Answer: It's a combination of the letters 3 and 4, which are called digits. Question: How many different ways can you arrange these three numbers? Answer: There are two ways to arrange them; one way will be "10" (three digits) or "5678". The other way would be "19", because there were five distinct numbers in the original sequence. So, we're asking whether it's possible for us to arrange all four numbers as combinations! To find out, let's see if we can rearrange the first number in the third position by using the same procedure as before. Let's start with the first digit. If we take the third digit and move it to the next column, then we get this arrangement: Now, it should come as no surprise that we've arranged our order correctly. But what about the fourth digit? Well, how do we go about arranging it properly so that it doesn't change positions when rearranging the other digits? Let's try starting from the last row. It seems like an impossible task, but we actually have something right here: the second digit must be the fifth digit since the previous place was already occupied by the third digit. So, we

**Attempt 2** (Speed: 50.99 tokens/sec, CPU)
> What is 2+2?
> ◦ Is it the same as 3 + 4 or - 10? In this problem, we are trying to find what the difference between two numbers. But in many situations you need both addition and subtraction! This can be a little tricky because sometimes you do not know which operation goes with which number. In other words, you have to figure out if there is some kind of relationship between them (or just guess). So, in order to solve these problems, we will use an important concept called "addition". We already talked about that earlier: when you add two things together, they add up to 5. So how would you like to say what this means? To answer this question mathematically, we need to think about what happens when you add one more thing than what was added before. That's right! If we multiply those two new additions together, then we get back our original sum. For example, if I had 8 apples and 6 oranges, my total weight now looks like this:
>
> 8 x 6 = 48 This tells us that every single apple adds up to 48 ounces while each orange weighs exactly half an ounce. And voila! We found the answer by adding another apple and finding

**Attempt 3**
> What is 2+2?
> How to Add 1 + 3 =
> To add two numbers, we use the addition formula: a + b = c. If you know one number and its product (a x b) or their difference (b x c), then it's easy to figure out the other number. For example, if I wanted to find out how many people are in my family, I could say "I have three brothers, two sisters, and two cousins." To determine which brother has more, just subtract the sister from the first brother, divide that by two, and multiply by two again to get the second sibling. The same goes for the fourth cousin!
> The formula can also be used when adding fractions with like denominators. To do this, simply add all of the numerators together, but keep the denominator as one unit instead of having the whole fraction on top of the bottom.
> For example, suppose I want to find out how many times more a gallon of gas costs than a gallon of oil. First, I would calculate the cost per gallon of gasoline using the following equation: gasoline $/gal = \dfrac{price}{quantity} oil $/g = \dfrac{\color{blue}{\text{

**Observation:** It did not answer “4” once. The base model does not treat the question as a question but as the beginning of a document, and continues that document – once as an “Answer/Question” quiz, once as a textbook explanation, once as a “How to Add” guide (even with a LaTeX formula, as on a web page). The text is fluent and grammatically correct but factually nonsensical (2+2 are “the letters 3 and 4”, 8×6 = the weight of apples). Every attempt is different → generation is random (sampling).

### Prompt: `Here is my top 10 list of landmarks to see in Paris:`

**Attempt 1** (Speed: 46.39 tokens/sec, CPU)
> Here is my top 10 list of landmarks to see in Paris:
> The 37th, I think it’s safe to say that most people are familiar with the Eiffel Tower. In fact, you could call it a landmark for the entire city. However, if you were looking at the tower from any other perspective, it would be considered an architectural marvel.
> 2.      The Eiffel Tower
> Paris is known as one of the world’s most beautiful cities, but it also has many cultural and historical attractions. One of those places is the Eiffel Tower. This building was designed by Gustave Eiffel, a French architect. It stands tall above the Place de la Concorde (the city center).
> 3.      The Eiffel Tower
> One of the largest structures in Europe, the Eiffel Tower is constructed out of steel and glass and can hold more than 65 million pounds of weight. It weighs almost 84 metric tons and measures about 30 meters high and 20 meters wide. The tower is located in the center of Paris on the rue Saint Denis.
> 4.      The Eiffel Tower
> Built in 1889 by Gustave Eiffel, the Eiffel

**Attempt 2** (Speed: 44.47 tokens/sec, CPU)
> Here is my top 10 list of landmarks to see in Paris.
> The Eiffel Tower:
> Paris, France - The Eiffel Tower is the world's tallest structure with a height of 853 meters (2,794 feet). It was completed in 1889 and has been a tourist attraction since then. The tower stands on the Champ de Mars, an area that had previously belonged to the Hotel de Ville.
> The Eiffel Tower can be seen from many different vantage points including the Pont des Arts (the art gallery), the Pont de l'Etoile (the public square) and the Pont des Arts (art museum). This landmark can also be accessed by plane or by car at a cost of around $6.3 million ($3,375). The tower is located about one kilometer east-southwest of the city centre and is approximately 2 km long. The exact origin of the name is unclear but it may have derived from the phrase "Et le tambour éléphant" ("And the elephant trampled").
> As you walk through the tower, you'll notice that its construction began when French architect Gustave Eiffel designed the "iron ring", which he attached to a wooden frame so as not to break under the weight of

**Attempt 3** (Speed: 47.95 tokens/sec, CPU)
> Here is my top 10 list of landmarks to see in Paris:
> This is one of the most beautiful cities on earth. It has a rich history and culture, making it the perfect city for anyone who wants to explore its different attractions. Here are some of the highlights you will find in Paris:
> The Eiffel Tower
> It was built in 1889 by Gustave Eiffel as a landmark symbol of the world's largest free-standing structure. It stands tall at over 375 meters above sea level and can be seen from almost every corner of France. The tower features three glass towers which help us visualize how much taller it is compared to other buildings.
> The Arc de Triomphe
> The Arc de Triomphe is a famous monument located in Paris that commemorates the Battle of the Teutoburg Forest. It is named after three generals, namely Gunther von Knyphausen (who led the troops), Ewald von Kleist (a German general) and Johann von Arnim (a Dutch general).
> The Eiffel Tower
> The Eiffel Tower is an iconic symbol of Paris with more than 2 million tourists visiting every year. Built between 1887 and 1889, the tower holds up to

**Observation (Paris):** The base model understood the *format* correctly (a “top 10” article, numbered items, landmark headings), but: (1) it gets stuck in a loop – the Eiffel Tower is repeated again and again, only 2 different landmarks in 3 attempts; (2) it massively hallucinates facts in a confident tone – height 30 m / 853 m / 375 m (in reality ~330 m), “steel and glass”, “rue Saint Denis”, “access by plane for $6.3 million”, the Arc de Triomphe commemorating the Battle of the Teutoburg Forest and named after German generals (in reality it celebrates French victories, mainly Napoleonic). Only the facts most common on the web remain true (1889, Gustave Eiffel, Champ de Mars) – the model “remembers” best what is repeated most often in the training data.


---

## B) Assistant – `HuggingFaceTB/SmolLM2-135M-Instruct`, Chat mode

System prompt (default): `You are a helpful assistant.`

### Prompt: `What is 2+2?`

**Attempt 1** (Speed: 46.23 tokens/sec, CPU)
> To calculate the sum of two numbers, you simply add them together. So, 2 + 2 equals 4. This simple addition operation helps us understand and work with mathematical concepts that involve adding or multiplying quantities.

**Attempt 2** (Speed: 40.89 tokens/sec, CPU)
> I'm sorry for any confusion. As an AI designed to assist with math and arithmetic operations, I don't have the ability to perform mathematical calculations directly. However, you can simply subtract 1 from 8 in your head (or mentally).
> 8 + 5 = 13

**Attempt 3** (Speed: 41.12 tokens/sec, CPU)
> Two and two is the sum of two numbers. It's a fundamental concept in mathematics that has numerous applications across various fields. In arithmetic, it can be used to represent quantities like ten grains of rice or twenty-five cents. In algebra, it can model linear relationships between variables, such as equations involving three numbers (x, y, z).
> In computer science, it's commonly used in algorithms for tasks like matrix multiplication, integer division, and determining the maximum possible value from an array. The expression "two plus two" also appears in the context of binary representation, where two 1s are added together to produce four 0s: 1 + 1 = 2.
> The mathematical notation 2 + 2 may seem simple at first glance, but understanding this equation provides insight into its significance in mathematics and beyond. By recognizing the equal sign (=), we're able to express these ideas mathematically using standard operations on integers and basic algebraic structures.

**Observation (2+2, assistant):** It answers *like an assistant* – addresses the user, explains, stops by itself and does not continue a document. But the correct “4” appears in only 1 of 3 attempts. Attempt 2: learned assistant phrases (“I'm sorry for any confusion. As an AI…”) used nonsensically + “8 + 5 = 13”. Attempt 3: a long, “smart-sounding” talk about the meaning of 2+2 that never gives the result. → Post-training changes *behaviour and format*, not abilities; a 135M model is too small for reliable arithmetic.

### Prompt: `Here is my top 10 list of landmarks to see in Paris:`

**Attempt 1** (Speed: 45.19 tokens/sec, CPU)
> Paris, the City of Light. Here's your top 10 list of landmarks to see in Paris:
>
> 1. Eiffel Tower (273 meters)
>    * The iconic iron lady stands tall at 328 meters above the city center.
> 2. Notre-Dame Cathedral (944 meters)
>    * This historic cathedral is famous for its Gothic architecture and serves as the heart of the City of Love.
> 3. Louvre Museum (565 meters)
>    * Home to thousands of artworks, including the Mona Lisa.
> 4. Arc de Triomphe (650 meters)
>    * A monumental arch that honors the soldiers who fought in World War I.
> 5. Arc de Triomphe (700 meters)
>    * This stunning arch was built to commemorate the bravery of the soldiers who lost their lives on the battlefields of the trenches.
> 6. Musée d'Orsay (751 meters)
>    * Home to the Musée des Beaux-Arts, an impressive collection showcasing art from France's classical heritage.
> 7. Arc de Triomphe (800 meters)
>    * This arch commemorates the soldiers who died during World War I.

**Attempt 2**
> Paris, France. Here's your top 10 list of landmarks to see in the heart of the City of Light:
>
> 1. Notre-Dame Cathedral (2)
> 2. Arc de Triomphe (3)
> 3. Louvre Museum (4)
> 4. Eiffel Tower (5)
> 5. Arc de Triomphe (6)
> 6. Seine River (7)
> 7. Louvre Museum (8)
> 8. Musée d'Orsay (9)
> 9. Palace of Versailles (10)
>
> Visit these iconic landmarks and take in the sights at the iconic Eiffel Tower for a panoramic view of Paris. Enjoy!

**Attempt 3** (Speed: 50.04 tokens/sec, CPU)
> Paris, the City of Light, boasts an impressive collection of historical sites and iconic landmarks. Here's your top 10 list:
>
> 1. Eiffel Tower (324 meters high)
> 2. Notre-Dame Cathedral (365 meters tall)
> 3. Louvre Museum (789 meters wide)
> 4. Arc de Triomphe (200 meters long)
> 5. Arc de Triomphe de la Ville (201 meters long)
> 6. Palais-Royal (204 meters long)
> 7. Arc de Triomphe de l'Armée (204 meters long)
> 8. Seine River (210 meters wide)
> 9. Champs-Élysées (215 meters wide)
> 10. Arc de Triomphe de l'Aube (221 meters long)
>
> Remember to take some time for relaxation and enjoy the sights and sounds of Paris!

**Observation (Paris, assistant):** Unlike the base model, it really *creates a list* for the user (addresses the user, markdown, numbering, closing sentence, stops by itself) and mentions more real landmarks (Notre-Dame, Louvre, Musée d'Orsay, Seine, Champs-Élysées, Palais-Royal). But it still: repeats items (Arc de Triomphe 3× in attempt 1, Louvre 2× in attempt 2), invents non-existent landmarks (“Arc de Triomphe de l'Aube / de l'Armée / de la Ville”), gives nonsensical numbers that just grow mechanically (Notre-Dame “944 m” / “365 m”; in reality towers of ~69 m), includes Versailles, which is not in Paris, and sometimes does not finish the list to 10. → The answer *looks* more professional and trustworthy than the base model's, which makes the hallucinations more dangerous.

---

## Overall comparison

| | Base (Completion) | Assistant (Chat) |
|---|---|---|
| Reaction to a question | continues the document (quiz, textbook, article) | answers the user |
| End | writes until it hits the limit | stops by itself |
| 2+2 = 4 | 0 / 3 | 1 / 3 |
| Paris – format | web article, repeats the Eiffel Tower | neat numbered list |
| Facts | strong hallucinations | still hallucinations, just better packaged |

**Conclusion:** post-training (SFT on conversations) changes the *behaviour and format* of the model into an assistant, but does not add knowledge – that comes from pre-training. A small model (135M) hallucinates in both versions.
