# Sources

Each source, what I took from it, and its limits.

1. [FBI Internet Crime Complaint Center, 2025 annual report, pages 25, 26, 47 and 48](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)  
   Losses and complaints for 2023 to 2025, and the figures for people aged 60 and over. The report prints two slightly different totals for that age group (pages 45 to 48). I use pages 47 and 48.
2. [Pew Research Center, links and AI summaries, July 2025](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/)  
   How often people click a link with and without an AI summary. US adults, March 2025, all search topics.
3. [The Points Guy, travel scams in Google's AI answers, October 2026](https://thepointsguy.com/news/travel-scam-google-ai-search-results)  
   The Swiss airline case, and Google's reply about its spam protections.
4. [Search Engine Land, Andrew Shotland's account, November 2026](https://searchengineland.com/google-ai-overviews-not-safe-ymy-502653)  
   A search expert's own account of calling a number from an AI Overview.
5. [Check Point, fake airline support numbers, October 2026](https://blog.checkpoint.com/research/how-fraudulent-airline-support-numbers-exploit-search-results-and-ai-generated-answers)  
   More than 20 travel brands copied, and no antivirus detections.
6. [Aurascape, fake support numbers in AI search, December 2025](https://aurascape.ai/resources/auralabs-research/llm-search-poisoning-fake-support-numbers/)  
   Fake airline numbers seen in Perplexity and Google AI Overviews. It gives examples, not a success rate.
7. [Google, fraud and scams advisory, December 2026](https://blog.google/innovation-and-ai/technology/safety-security/fraud-scams-advisory-december-2026/)  
   Google's description of the tactic and of its own defences.
8. [PoisonedRAG, USENIX Security 2025](https://www.usenix.org/conference/usenixsecurity25/presentation/zou-poisonedrag)  
   Five planted texts per question, 90% attack success.
9. [SearchGEO, how far search agents can be trusted, arXiv 2606.16821, 2026](https://arxiv.org/abs/2606.16821)  
   13 models, 44 questions, and the warning prompt. It used saved search results, not live search, and did not test phone numbers.
10. [Data-void exploits in web-searching LLMs, arXiv 2610.30365, 2026](https://arxiv.org/abs/2610.30365)  
   56 planted pages and 504 answers from ChatGPT, Gemini and Perplexity.
11. [Seer Interactive, phone numbers given by AI models, December 2025](https://www.seerinteractive.com/insights/ai-models-provide-incorrect-phone-numbers-36-of-the-time-heres-what-you-can-do)  
   36% of numbers did not match the company's customer service page. A mismatch is not proof of a scam or even of a wrong number, and the agency sells related services.

## My own calculations

These come from the FBI figures in `data/fbi_tech_support_losses.csv`.

| Figure | Working |
|---|---|
| Losses up 131% | $2,134,675,818 ÷ $924,512,658 |
| Complaints up 27% | 47,794 ÷ 37,560 |
| Average loss per complaint, $24,600 to $44,700 | Losses ÷ complaints, 2023 and 2025 |
| People aged 60 and over: 45% of complaints | 21,334 ÷ 47,794 |
| People aged 60 and over: 49% of losses | $1,040,879,243 ÷ $2,134,675,818 |
