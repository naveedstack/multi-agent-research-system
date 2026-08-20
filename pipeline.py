from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

def run_research_pipeline(topic: str) -> dict:
    state = {}


    # Step 1: Search agent implmentation
    print("\n"+" ="*50)
    print("step 1 - Search agent is working")
    print(" ="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user", f"find recent, reliable and detailed information about: {topic}")]
    })
    state['search_result'] = search_result["messages"][-1].content

    print("\n Search Result is \n", state['search_result'])

    # Step 2: Scraping agent implementation
    print("\n\n"+" ="*50)
    print("step 2 - Scraping agent is working")
    print(" ="*50)

    scrape_agent = build_reader_agent()
    scrapped_result = scrape_agent.invoke({
        "messages": [("user",
                     f"Base on the following search results about topic: {topic}, "
                     f"Pick the most relevent URL and scrape it for deeper content. \n\n "
                     f"search result:\n {state['search_result'][:800]}"
                    )]
    })
    state['scrapped_result'] = scrapped_result["messages"][-1].content

    print("\n Scrapped result is \n", state['scrapped_result'])

    # Step 3 Writer chain implementation
    print("\n\n"+" ="*50)
    print("step 3 - Writer chain is working")
    print(" ="*50)

    combined_research = (
    f"SEARCH RESULTS : \n {state['search_result']} \n\n"
    f"DETAILED SCRAPED CONTENT : \n {state['scrapped_result']}"
)

    report = writer_chain.invoke({
        "topic": topic,
        "research": combined_research
    })
    state['report'] = report

    print("\n final report is: \n", state['report'])

    # Step 3 Critic chain implementation
    print("\n\n"+" ="*50)
    print("step 4 - Critic chain is working")
    print(" ="*50)

    critics = critic_chain.invoke({
        "report": report
    })
    state['critics'] = critics

    print("\n critics result: \n", state['critics'])
    return state

if __name__ == "__main__":
    topic = input("\n Enter a research topic: ")   
    run_research_pipeline(topic)