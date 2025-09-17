import streamlit as st
from langchain.prompts import PromptTemplate
from langchain_community.llms import CTransformers

#get the model
def getLlamamodel(input_text,no_words,blog_style):
    llm = CTransformers(model="./models/llama-2-7b-chat.ggmlv3.q8_0.bin",
                         model_type="llama",
                         config ={'temperature':0.01,
                         'max_new_tokens':256})
    
    #prompt template
    template = """
        Write a detailed blog on the topic '{input_text}' in {no_words} words. 
        The blog is for {blog_style}. Make it engaging and informative. 
        """ 

    prompt = PromptTemplate(input_variables=['input_text','no_words','blog_style'],
                            template=template)

    #get response
    response=llm(prompt.format(blog_style=blog_style,input_text=input_text,no_words=no_words))
    print(response)
    return response 
    


#ui design
st.set_page_config(page_title="Generate Blogs",
                    page_icon="🤖",
                    layout ="centered",
                    initial_sidebar_state="collapsed")
st.header("Generate Blogs with AI 🤖")
input_text = st.text_input("Enter a topic for the blog:")

#adding two more fields
col1,col2=st.columns([5,5])

with col1:
    num_words =st.text_input("Number of words:")

with col2:
    blog_style =st.selectbox("Blog is for:",
                             ("Researchers","Data Scientist","Common People"),index=0)
    
submit = st.button("Generate")

#final response
if submit:
    st.write(getLlamamodel(input_text,num_words,blog_style))

