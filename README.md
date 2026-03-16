📚 Book Tracker App
A sleek, interactive web application built with Streamlit to manage your personal library. This app allows you to track books, fetch covers via ISBN, manage reading statuses, and visualize your reading habits through a statistics dashboard.
✨ Features
Add Books: Input details like Title, Author, ISBN, Genre, and Format.
Automatic Covers: Automatically fetches book cover images from the Open Library API using the ISBN provided.
Inline Editing: Use the interactive data editor to update book details on the fly.Inventory Management: Easily delete entries or bulk-edit your collection.
Visual Statistics: * Track totals for Fiction vs. Non-Fiction.Monitor your "To-Be-Read" (TBR) vs. "Read" counts.View a distribution of book formats (Hardcover, Ebook, etc.) via pie charts.Data Persistence: Saves your collection locally to a books_data.csv file so your data persists between sessions.
🚀 Getting Started
PrerequisitesEnsure you have Python 3.8+ installed on your machine.Installation
Clone the repository:Bashgit clone https://github.com/yourusername/book-tracker.git
cd book-tracker
Install dependencies:Bashpip install streamlit pandas matplotlib
Running the AppLaunch the application using the following command:Bashstreamlit run app.py
(Replace app.py with the actual name of your python file)🛠️ Project Structureapp.py: The main Streamlit application logic.books_data.csv: Local database file (generated automatically upon adding your first book).Open Library API: Used for fetching cover thumbnails dynamically.
📊 Dashboard OverviewFeatureDescriptionNavigationSidebar toggle between the "Add/Edit" view and the "Stats" dashboard.Data EditorA dynamic table allowing for spreadsheet-like editing of your library.MetricsHigh-level counters for total books, read status, and category.VisualsBar charts and pie charts for quick insights into your reading diversity.📝 Usage TipsISBN Matters: To see book covers, ensure you enter a valid 10 or 13-digit ISBN.Save Changes: After editing the table or deleting books, remember to click the "Save Changes" button to write the updates to the CSV file.TBR List: Use the "Read/TBR" dropdown to plan your future reading and see how your backlog grows in the Stats tab.