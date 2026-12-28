import os
from crewai import Agent, Crew, Process, Task

def worker(role):
    return Agent(role=role, goal="Preserve exact policy terms",
                 backstory="You audit store policies.", llm=os.environ["MODEL"],
                 allow_delegation=False, max_iter=3)

a, b = worker("Writer"), worker("Reviewer")
draft = Task(description="Summarize: Returns within 30 days.", agent=a,
             expected_output="One sentence")
audit = Task(description="Compare draft with the original: Returns within 30 days.",
             expected_output="Verdict with evidence", agent=b, context=[draft])
print(Crew(agents=[a,b], tasks=[draft,audit], process=Process.sequential).kickoff().raw)
