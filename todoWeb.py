import streamlit
import streamlit as st
import functions
todos = functions.read_todo()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todo(todos)


# print(todos)
st.title("My Todo App")
st.subheader("This is my my todo app")
st.write("This an app to manage your daily todos")
st.checkbox("First Todo")
st.checkbox("Second Todo")
for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo,key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todo(todos)
        del st.session_state[todo]
        st.rerun()




st.text_input(label="Enter a todo",placeholder="Enter a todo",
              on_change=add_todo,key="new_todo")
st.session_state