\# CrewAI Research \& Writer Crew



A small team of AI agents, built with CrewAI, that researches a topic on the web, writes a short article, and reviews it for accuracy.



\## How it works



1\. \*\*Researcher\*\*: searches the web (Serper) and lists 5 key points with source links.

2\. \*\*Writer\*\*: turns those notes into a \~200-word article with a Sources list.

3\. \*\*Reviewer\*\*: checks the draft against the research notes and fixes unsupported claims.



The final article is saved as `article.md`, and the first draft as `draft.md`.



\## Tools used



\- Python 3.12

\- CrewAI

\- Google Gemini (the language model)

\- Serper (web search)



\## Setup



1\. Install Python 3.12 and create a virtual environment:



```

py -3.12 -m venv venv

venv\\Scripts\\activate

```



2\. Install the packages:



```

python -m pip install "crewai\[google-genai]" crewai-tools python-dotenv

```



3\. Create a file named `.env` in the project folder with your own keys:



```

GEMINI\_API\_KEY=your\_gemini\_key

SERPER\_API\_KEY=your\_serper\_key

```



4\. Run it:



```

python main.py

```



Type a topic when asked, for example: `AI job market in India 2026`.



\## Other files



\- `test\_key.py`: checks that your Gemini key works.

\- `check\_links.py`: tests whether the links in `article.md` open.

\- `show\_article.py`: shows the article in your browser with clickable links.



\## Limits



\- The Reviewer checks the article against the Researcher's notes, not against the internet. Always click the source links yourself.

\- Numbers about the future are projections, not facts.

\- API keys stay in `.env`, which is never uploaded.



\## Author



Vishruti, B.E. Computer Science (AI \& ML), Mumbai University.

