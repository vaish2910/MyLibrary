
import streamlit as st
import pandas as pd
import os

DATA_FILE = "books_data.csv"

# Load books from file if exists
def load_books():
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        # Fill missing columns if any
        for col in ["Book Name", "Author", "ASIN", "ISBN", "Fiction/Non-Fiction", "Genre", "Format", "Pages", "Read/TBR", "Cover"]:
            if col not in df.columns:
                df[col] = ""
        return df.to_dict("records")
    return []

# Save books to file
def save_books(books):
    pd.DataFrame(books).to_csv(DATA_FILE, index=False)

# Session state for book data
if "books" not in st.session_state:
    st.session_state["books"] = load_books()

st.set_page_config(page_title="Book Tracker", layout="wide")

# Session state for book data
if "books" not in st.session_state:
    st.session_state["books"] = []

st.title("📚 Book Tracker App")

menu = st.sidebar.selectbox("Navigate", ["Add Book", "Stats"])

if menu == "Add Book":
    st.header("Add a Book")
    with st.form("book_form"):
        col1, col2 = st.columns(2)
        name = st.text_input("Book Name", key="book_name")
        author = st.text_input("Author", key="author")
        asin = st.text_input("ASIN", key="asin")
        isbn = st.text_input("ISBN", key="isbn")
        fiction = st.selectbox("Fiction/Non-Fiction", ["Fiction", "Non-Fiction"], key="fiction")
        genre = st.text_input("Genre", key="genre")
        format_ = st.selectbox("Format", ["Hardcover", "Paperback", "Ebook", "Audiobook"], key="format")
        pages = st.number_input("Pages", min_value=1, step=1, value=1, key="pages")
        read_tbr = st.selectbox("Read/TBR", ["Read", "TBR"], key="read_tbr")
        submitted = st.form_submit_button("Add Book")
        if submitted:
            cover_url = None
            if isbn:
                cover_url = f"https://covers.openlibrary.org/b/isbn/{isbn}-M.jpg"
            st.session_state["books"].append({
                "Book Name": name,
                "Author": author,
                "ASIN": asin,
                "ISBN": isbn,
                "Fiction/Non-Fiction": fiction,
                "Genre": genre,
                "Format": format_,
                "Pages": pages,
                "Read/TBR": read_tbr,
                "Cover": cover_url
            })
            save_books(st.session_state["books"])
            st.success(f"Added '{name}'!")
            # Clear form fields by resetting keys
            st.session_state["book_name"] = ""
            st.session_state["author"] = ""
            st.session_state["asin"] = ""
            st.session_state["isbn"] = ""
            st.session_state["fiction"] = "Fiction"
            st.session_state["genre"] = ""
            st.session_state["format"] = "Hardcover"
            st.session_state["pages"] = 1
            st.session_state["read_tbr"] = "Read"


    if st.session_state["books"]:
        st.subheader("Books List")
        df = pd.DataFrame(st.session_state["books"])


        # Add Sr. No. as first column
        edit_df = df.copy().drop(columns=["Cover"])
        edit_df.insert(0, "Sr. No.", range(1, len(edit_df) + 1))

        st.subheader("Edit Book Table")
        edited = st.data_editor(
            edit_df,
            num_rows="dynamic",
            width=None,
            key="edit_table"
        )

        # Multi-select delete field
        st.subheader("Delete Books")
        del_indices = st.multiselect(
            "Select books to delete:",
            options=list(edited.index),
            format_func=lambda i: f"{edited.at[i, 'Sr. No.']}. {edited.at[i, 'Book Name']}"
        )
        if st.button("Delete Selected Books") and del_indices:
            # Remove selected books
            edited = edited.drop(del_indices).reset_index(drop=True)
            edited["Sr. No."] = range(1, len(edited) + 1)
            st.success(f"Deleted {len(del_indices)} books. Click 'Save Changes' to confirm.")

        if st.button("Save Changes"):
            # Update session state with edited values
            new_books = []
            for _, row in edited.iterrows():
                # Only use ISBN for cover
                isbn_val = row.get("ISBN", "")
                cover_url = f"https://covers.openlibrary.org/b/isbn/{isbn_val}-M.jpg" if isbn_val else None
                # Remove Sr. No. from dict
                book = {k: v for k, v in row.items() if k != "Sr. No."}
                book["Cover"] = cover_url
                new_books.append(book)
            st.session_state["books"] = new_books
            save_books(st.session_state["books"])
            st.success("Book table updated!")

        # Show cards for all books (including new/edited ones)
        df = pd.DataFrame(st.session_state["books"])
        for idx, row in df.iterrows():
            st.markdown(f"### {idx+1}. {row['Book Name']}")
            cols = st.columns([1, 4])
            cover = row.get("Cover")
            if isinstance(cover, str) and cover.strip():
                cols[0].image(cover, width=80, caption="Cover")
            else:
                cols[0].write("No cover")
            info = f"**Author:** {row['Author']}  \n**ASIN:** {row['ASIN']}  \n**ISBN:** {row['ISBN']}  \n**Fiction/Non-Fiction:** {row['Fiction/Non-Fiction']}  \n**Genre:** {row['Genre']}  \n**Format:** {row['Format']}  \n**Pages:** {row['Pages']}  \n**Read/TBR:** {row['Read/TBR']}"
            cols[1].markdown(info)

elif menu == "Stats":
    st.header("📊 Book Stats")
    books = st.session_state["books"]
    if not books:
        st.info("No books added yet.")
    else:
        df = pd.DataFrame(books)
        total_books = len(df)
        fiction_count = (df["Fiction/Non-Fiction"] == "Fiction").sum()
        nonfiction_count = (df["Fiction/Non-Fiction"] == "Non-Fiction").sum()
        read_count = (df["Read/TBR"] == "Read").sum()
        tbr_count = (df["Read/TBR"] == "TBR").sum()

        stat_cols = st.columns(5)
        stat_cols[0].metric("Total Books", total_books)
        stat_cols[1].metric("Fiction", fiction_count)
        stat_cols[2].metric("Non-Fiction", nonfiction_count)
        stat_cols[3].metric("Read", read_count)
        stat_cols[4].metric("TBR", tbr_count)

        st.bar_chart(df["Fiction/Non-Fiction"].value_counts())
        st.bar_chart(df["Read/TBR"].value_counts())

        # Pie chart for Format
        st.subheader("Book Format Distribution")
        format_counts = df["Format"].value_counts()
        st.pyplot(
            pd.DataFrame({"count": format_counts}).plot.pie(y="count", autopct="%1.1f%%", legend=False, ylabel="").get_figure()
        )
