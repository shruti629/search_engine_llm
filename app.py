import streamlit as st
from langchain_groq import ChatGroq
from langchain_community.utilities import ArxivAPIWrapper, WikipediaAPIWrapper
from langchain_community.tools import ArxivQueryRun,WikipediaQueryRun,DuckDuckGoSearchRun
from langchain.agents import initialize_agent, AgentType
from langchain.callbacks import StreamlitCallbackHandler
import os
from dotenv import load_dotenv


## Arxiv and wikipedia Tools
#api_wrapper_wiki= WikipediaAPIWrapper(top_k_results=1,doc_content_chars_max=250)

#wiki=WikipediaAPIWrapper(api_wrapper=api_wrapper_wiki)
wiki = WikipediaAPIWrapper()

# Wrap in a tool (this adds is_single_input and others internally)
wiki_tool = WikipediaQueryRun(api_wrapper=wiki)

api_wrapper_arxiv=ArxivAPIWrapper(top_k_results=1,doc_content_chars_max=250)
arxiv=ArxivQueryRun(api_wrapper=api_wrapper_arxiv)

search=DuckDuckGoSearchRun(name="Search")


st.title(" Langchain - Chat with search")

## Sidebar for settings
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter your Groq API Key", type="password")

if "messages" not in st.session_state:
    st.session_state["messages"]=[
         {"role": "assistant", "content": "Hii, I am a chatbot who can search the web . How can I help you"}

    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])


if prompt := st.chat_input(placeholder="What is Artificial Intelligence?") and api_key:
    st.session_state.messages.append({"role":"user","content":prompt})
    st.chat_message("user").write(prompt)

    llm=ChatGroq(groq_api_key=api_key,model_name="llama2-70b-4096",streaming=True)
    tools=[arxiv,wiki_tool,search]

    search_agent=initialize_agent(tools,llm,agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,handlings_parsing_errors=True,verbose=True, return_intermediate_steps=True)

    with st.chat_message("assistant"):
        st_cb=StreamlitCallbackHandler(st.container(),expand_new_thoughts=False)
        #response=search_agent.run(st.session_state.messages,callbacks=[st_cb])
        response = search_agent.invoke({"input": prompt, "chat_history": st.session_state.get("chat_history", [])},
    callbacks=[st_cb])

        st.session_state.messages.append({"role": "assistant", "content": response["output"]})
        st.write(response["output"])

        #st.session_state.messages.append({"role":"assistant","content":response})
      

   
