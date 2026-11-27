from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM
from crewai_tools import SerperDevTool

load_dotenv()

llm = LLM(model="gemini/gemini-flash-lite-latest")
search_tool = SerperDevTool()

# Agent 1: the Researcher (has web search)
researcher = Agent(
    role="Researcher",
    goal="Find clear, useful, up-to-date facts about a topic using web search",
    backstory="You are a careful researcher who checks the web and explains things simply.",
    tools=[search_tool],
    llm=llm,
    verbose=True,
)

#  Agent 2: the Writer 
writer = Agent(
    role="Writer",
    goal="Turn research notes into a short, friendly article for beginners",
    backstory="You are a writer who makes complex topics easy to understand.",
    llm=llm,
    verbose=True,
)

#  Agent 3: the Reviewer 
reviewer = Agent(
    role="Reviewer",
    goal="Make sure every claim in the article is supported by the research notes",
    backstory=(
        "You are a strict but fair editor. You never add new facts. "
        "You only fix or remove what the research notes do not support."
    ),
    llm=llm,
    verbose=True,
)

#  Task 1: research 
research_task = Task(
    description=(
        "Search the web for the topic: {topic}. "
        "List 5 key points a beginner should know, based on what you find. "
        "After each point, add the website name and link it came from. "
        "Only use links that appeared in your search results. Never invent a link."
    ),
    expected_output="5 bullet points, each followed by its source name and link.",
    agent=researcher,
)

#  Task 2: write the draft 
write_task = Task(
    description=(
        "Using the research notes, write a short article (about 200 words) on: {topic}. "
        "Mention where key numbers come from (for example, 'according to a Bain report'). "
        "End with a 'Sources' list of the links from the notes."
    ),
    expected_output="A short article with a title, introduction, conclusion, and a Sources list.",
    agent=writer,
    context=[research_task],
    output_file="draft.md",
)

#  Task 3: review the draft 
review_task = Task(
    description=(
        "Compare the draft article with the research notes. "
        "Fix or remove any claim, number, or sentence that the notes do not support. "
        "If the notes describe something as a forecast or projection, the article must say so. "
        "Keep only links that appear in the research notes. Do not add new facts. "
        "Return the corrected final article, then add a short section called "
        "'Review notes' with 2 or 3 bullets saying what you changed "
        "(or 'No changes needed')."
    ),
    expected_output="The final corrected article with a Sources list, followed by 'Review notes'.",
    agent=reviewer,
    context=[research_task, write_task],
    output_file="article.md",
)

crew = Crew(
    agents=[researcher, writer, reviewer],
    tasks=[research_task, write_task, review_task],
    verbose=True,
)

topic = input("Enter a topic: ")
result = crew.kickoff(inputs={"topic": topic})
print(result)