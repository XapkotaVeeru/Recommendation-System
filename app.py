import streamlit as st
from recommender import recommend


st.set_page_config(
    page_title="AI Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Movie Recommender")

st.write(
    """
    Describe what kind of movie you want to watch.

    Examples:
    - A funny action movie with superheroes
    - A dark mind-bending sci-fi movie
    - A romantic movie that will make me cry
    - A family adventure movie
    """
)

# -----------------------------
# User Input
# -----------------------------

query = st.text_input(
    "What do you want to watch?",
    placeholder="I want a fun action movie with comedy"
)

num_results = st.slider(
    "Number of recommendations",
    min_value=3,
    max_value=10,
    value=5
)

if st.button("🎥 Recommend Movies"):

    if query.strip() == "":
        st.warning("Please describe the type of movie you want.")

    else:

        with st.spinner("Finding movies..."):

            results = recommend(
                query,
                top_k=num_results
            )

        st.subheader("Recommended Movies")

        for movie in results:

            with st.container(border=True):

                col1, col2 = st.columns([1, 3])

                with col1:

                    if movie.get("poster"):

                        st.image(
                            movie["poster"],
                            width=150
                        )

                    else:
                        st.write("🎬")

                # Details
                with col2:

                    st.markdown(
                        f"## {movie['title']}"
                    )

                    st.write(
                        f"⭐ Rating: {movie['rating']}"
                    )

                    st.write(
                        f"📅 Release Date: {movie['release_date']}"
                    )

                    st.write(
                        f"Similarity Score: {movie['score']}"
                    )

                    st.write(
                        movie["overview"]
                    )