import streamlit as st
import pandas as pd
import threading
import queue
import time

import main
import graph_visualizer


st.title("Identity Linker")

username = st.text_input("Enter username")

result_queue = queue.Queue()

results = []

table = st.empty()

progress = st.progress(0)


def worker():
    main.run(username, result_queue)


if st.button("Scan"):

    results.clear()

    thread = threading.Thread(target=worker)
    thread.start()

    count = 0

    while thread.is_alive() or not result_queue.empty():

        try:

            result = result_queue.get_nowait()

            results.append(result)

            df = pd.DataFrame(results)

            table.dataframe(df)

            count += 1

            progress.progress(min(count / 100, 1.0))

        except queue.Empty:

            time.sleep(0.1)

    graph_visualizer.generate_graph()

    with open("graph.html", "r", encoding="utf-8") as f:
        st.components.v1.html(f.read(), height=600)

    st.success("Scan complete")
