import streamlit as st
import altair as alt
import sqlite3
import pandas as pd
from transformers import AutoTokenizer, T5ForConditionalGeneration

# Initialize tokenizer and model
tokenizer = AutoTokenizer.from_pretrained("results/")
model = T5ForConditionalGeneration.from_pretrained("results/")

# Connect to SQLite database
conn = sqlite3.connect('internship.db')
cursor = conn.cursor()

# Streamlit application title
st.title('Internship Text2SQL Application')

# Streamlit widgets
selected_table = st.selectbox('Select a table:', ['Users', 'Products', 'Orders', 'OrderItems', 'Categories', 'Reviews'])
text_query = st.text_input('Enter your query:')

# Table for storing text query inputs and corresponding SQL query output
cursor.execute('''
    CREATE TABLE IF NOT EXISTS QueryTable(
        PrevQuery TEXT,
        SQLQuery TEXT
    )''')

# Fetch saved queries from the database
cursor.execute('SELECT PrevQuery, SQLQuery FROM QueryTable')
saved_queries = cursor.fetchall()
query_dict = {query[0]: query[1] for query in saved_queries}

# Selectbox for saved queries
saved_query = st.selectbox('Select a saved query to load:', [''] + list(query_dict.keys()))
load_query = st.button('Load Query')

# Load selected query
if load_query and saved_query:
    text_query = saved_query
    st.text_input('Enter your query:', value=text_query, key='loaded_query')

# Table headers mapping
table_headers = {
    'Users': ['UserID', 'Username', 'Email', 'RegistrationDate'],
    'Products': ['ProductID', 'Name', 'Description', 'Price', 'CategoryID'],
    'Orders': ['OrderID', 'UserID', 'OrderDate', 'TotalAmount'],
    'Order_items': ['OrderItemID', 'OrderID', 'ProductID', 'Quantity', 'Price'],
    'Categories': ['CategoryID', 'Name', 'ParentCategoryID'],
    'Reviews': ['ReviewID', 'UserID', 'ProductID', 'Rating', 'Comment', 'ReviewDate']
}

def test_example(input_text, table_name):
    headers = table_headers.get(table_name, [])
    formatted_input = 'translate to SQL: ' + input_text + ' table_headers: ' + ', '.join(headers)
    input_ids = tokenizer.encode(formatted_input, return_tensors='pt')
    
    # Generate the output
    output_ids = model.generate(input_ids, max_length=32)
    output_text = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    output_text = output_text.replace('table', table_name)

    return output_text

# THIS IF STATEMENT IS FOR ENTERING NEW QUERY ENTRY
if text_query and not load_query:
    # Generate SQL query from txt query
    sql_query = test_example(text_query, selected_table)
    st.write('Generated SQL Query:', sql_query)

    try:
        result_df = pd.read_sql_query(sql_query, conn)
        cursor.execute('INSERT INTO QueryTable (PrevQuery, SQLQuery) VALUES (?, ?)', (text_query, sql_query))
        conn.commit()
        st.write('Query Results:', result_df)
        
        #Visualization
        if not result_df.empty:
            st.write('Visualization:')
            st.bar_chart(result_df)
            
    except Exception as e:
        st.error(f'Error executing query: {e}')

# THIS ELIF STATEMENT IS FOR LOADING PREVIOUS QUERY
elif load_query and saved_query:
    # Display saved SQL query
    st.write('Loaded SQL Query:', query_dict[saved_query])

    try:
        result_df = pd.read_sql_query(query_dict[saved_query], conn)
        st.write('Query Results:', result_df)
        
        #Visualization
        if not result_df.empty:
            st.write('Visualization:')
            st.bar_chart(result_df)
            
    except Exception as e:
        st.error(f'Error executing query: {e}')
