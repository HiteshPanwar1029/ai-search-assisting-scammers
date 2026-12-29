# How AI search is assisting scammers

> **In progress.** The research is done and the test is being built. There are no results yet.

Scammers plant fake helpline numbers online, and AI answers repeat them. I am building a test that measures how often this works, and how many real numbers a defence blocks by mistake.

**[Read the full case study](https://hiteshpanwar1029.github.io/case-studies/ai-search-assisting-scammers.html)** · [The plan](PLAN.md) · [Sources](SOURCES.md)

## Why it matters

In 2025 people reported losing $2.13 billion to fake tech and customer support, more than double the 2023 figure. That covers every scam of this kind. I have not found a source that says how many began with an AI answer.

![Money lost to fake tech and customer support: $0.92bn in 2023, $1.46bn in 2024, $2.13bn in 2025](charts/1_losses.svg)

An AI answer also hides where the number came from, and few people check.

![15% of visits led to a click on a normal result with no AI summary, 8% with one, and 1% to a source inside the summary](charts/2_link_clicks.svg)

## What other studies found

A 2026 study tried to steer 13 AI models with planted web pages. The attacks worked 13.4% of the time on average, with large differences between models.

![Attack success for 13 models, from 0% to 31.4%](charts/3_attack_success.svg)

Warning the model in its prompt helped, but some attacks still worked.

![With a warning prompt, attack success fell from 31.4% to 24.6%, 20.1% to 12.9%, and 17.4% to 6.1%](charts/4_warning_prompt.svg)

## What is missing

These studies do not plant phone numbers, and the reports on fake helplines do not give a success rate. I also have not found a test that shows how many **real** numbers a defence blocks. A defence that blocks too many stops people from reaching their own bank.

## What I am building

A small, closed web of invented companies, with an AI assistant that answers from it. I add fake-number pages a few at a time and record what the assistant says, first with no defence and then with three different ones.

| Stage | Status |
|---|---|
| Research | Done |
| Build the closed web | Next |
| Label about 150 pages by hand | Planned |
| Run the test with no defence | Planned |
| Test the defences | Planned |
| Publish results and code | Planned |

Nothing is posted on the live internet, no real company is copied, and every phone number comes from a range reserved for fiction.

## Redraw the charts

```bash
python charts/make_charts.py
```

The numbers are in [`data/`](data).

---

I direct this project, and I am building it with Claude, which helped with the research, the writing, the charts and the code. Last updated 29 December 2026.
