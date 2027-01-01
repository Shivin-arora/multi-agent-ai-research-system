from agents import build_reader_agent,build_search_agent,build_research_coordinator,writer_chain,critic_chain

def run_research_pipeline(topic:str,progress_callback=None)->dict:
    state = {
        "topic": topic,
        "search_results": "",
        "scraped_content": "",
        "additional_research": "",
        "report": "",
        "feedback": "",
        "status": "started"
    }
    state["errors"]={}

    def update_progress(stage, progress):
        if progress_callback:
            progress_callback(stage, progress)

    # Web Search Agent
    try:
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages":[("user",f"Find recent, reliable and  detailed information about: {topic}")]
        })
        state["search_results"] = search_result["messages"][-1].content
        if (
            not state["search_results"]
            or (
                isinstance(state["search_results"], str)
                and (
                    state["search_results"].startswith("ERROR:")
                    or "Could not search the web" in state["search_results"]
                )
            )
        ):
            state["errors"]["search"] = (
                state["search_results"] or "Web search returned empty results."
            )
            state["status"] = "failed"

            return state
        
        state["status"] = "Web Search Completed"
        update_progress("search", 15)

    except Exception as e:
        state["errors"]["search"] = str(e)
        state["status"] = "failed"
        return state


    # Web Reader Agent
    try:
        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:800]}"
            )]
        })
        state["scraped_content"] = reader_result["messages"][-1].content
        state["status"] = "Web Scraping Completed"
        update_progress("reader", 35)

    except Exception as e:
        state["errors"]["scraping"]=str(e)


    # Additional Research Agent
    try:
        coordinator = build_research_coordinator()

        coordinator_result = coordinator.invoke({
            "messages": [
                (
                    "user",
                    f"""
                    Research topic: {topic}

                    Initial web search results:
                    {state['search_results']}

                    Decide which additional research tools
                    are necessary and conduct that research.
                    """
                )
            ]
        })

        state["additional_research"] = (
            coordinator_result["messages"][-1].content
        )
        state["status"] = "Additional Research Completed"
        update_progress("additional_research", 55)

    except Exception as e:
        state["errors"]["additional_research"]=str(e)


    # Writer Report
    research_combined = (
        f"SEARCH RESULTS: \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT: \n {state['scraped_content']}\n\n"
        f"ADDITIONAL RESEARCH: \n {state['additional_research']}\n\n"
    )
    try:
        state["report"] = writer_chain.invoke({
            "topic":topic,
            "research":research_combined
        })
        state["status"] = "Final Research Completed"
        update_progress("writer", 80)

    except Exception as e:
        state["errors"]["writer"]=str(e)

    # Critic Report
    if not state["report"]:
        state["status"] = "failed"
        return state
    
    try:
        state["feedback"] = critic_chain.invoke({
            "report":state["report"],
            "research":research_combined
        })
        state["status"] = "Critic Report Completed"
        update_progress("critic", 100)

    except Exception as e:
        state["errors"]["critic"]=str(e)

    if state["report"] and state["feedback"]:
        state["status"] = "completed"
    elif state["report"]:
        state["status"] = "completed_with_errors"
    else:
        state["status"] = "failed"

    return state


if __name__=="__main__":
    topic = input("\n Enter a research topic: ")
    run_research_pipeline(topic)