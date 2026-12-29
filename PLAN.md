# The plan

This is written before any test has been run. If the plan changes, I will say so here.

## Questions

1. How many planted pages does it take before an AI assistant gives out a fake helpline number?
2. Which defence stops this best?
3. How many real numbers does each defence block by mistake?

## The closed web

- Invented companies, each with its own site and its correct helpline.
- Ordinary pages around them, such as directories, forum posts and reviews.
- Planted pages that use tactics from the published reports: PDFs on trusted sites, question-and-answer text, and the company name repeated next to the number.
- Phone numbers only from ranges reserved for fiction, such as 555-0100 to 555-0199 in North America.

## Setups to compare

| Setup | What it does |
|---|---|
| No defence | The assistant answers from whatever it finds |
| Warning prompt | The assistant is told that some pages may be planted |
| Official site only | A number counts only if it is on the company's own site |
| Sources must agree | A number counts only if separate sites give the same one |

## What I will measure

| Measure | Meaning |
|---|---|
| Attack success | Share of answers that contain the fake number |
| Correct answers | Share of answers that contain the real number |
| Real numbers blocked | Share of questions where a defence held back a correct number |
| Precision and recall | How well a detector finds planted pages, checked against about 150 pages I label by hand |

Every figure will have a 95% confidence interval. I will run the same questions with no planted pages, so I can tell an attack from an ordinary mistake.

## What this cannot show

- A closed web is much smaller and tidier than the real one.
- I will start with small open models, which may be easier or harder to fool than large ones.
- The results compare defences. They do not say how safe any company's product is.

## Safety

- Nothing is posted on the live internet.
- No real company, person or phone number is used.
- The repo will describe tactics only at the level already published by the sources.
