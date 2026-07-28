import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="DataStart Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.title("📊 DataStart Interactive Dashboard")
st.caption("Upload a CSV dataset to explore, clean, and visualize your data.")


with st.sidebar:
    st.header("⚙️ Configuration")
    uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])
    st.markdown("---")
    st.markdown("### About")
    st.info("This app allows rapid exploratory data analysis (EDA) and simple data cleaning.")
    reset_button = st.button("Reset Dataset", key="reset_dataset_btn")


if uploaded_file is not None:

    df_raw = pd.read_csv(uploaded_file)
    

    if "df" not in st.session_state or reset_button:
        st.session_state.df = df_raw.copy()
    
    df = st.session_state.df


    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Rows", f"{df.shape[0]:,}")
    m2.metric("Total Columns", df.shape[1])
    m3.metric("Missing Cells", f"{df.isnull().sum().sum():,}")
    m4.metric("Duplicate Rows", f"{df.duplicated().sum():,}")

    st.markdown("---")


    tab_overview, tab_cleaning, tab_charts = st.tabs([
        "📋 Data Overview", 
        "🛠️ Data Cleaning", 
        "📈 Visualizations"
    ])


    with tab_overview:
        col_left, col_right = st.columns([3, 2])
        
        with col_left:
            st.subheader("Data Preview")
            st.dataframe(df.head(10), use_container_width=True)
            
        with col_right:
            st.subheader("Descriptive Statistics")
            st.dataframe(df.describe().T, use_container_width=True)


    with tab_cleaning:
        st.subheader("Missing Values Summary")
        
        missing_df = df.isnull().sum().reset_index()
        missing_df.columns = ["Column", "Missing Count"]
        missing_df["Missing (%)"] = (missing_df["Missing Count"] / len(df) * 100).round(2)
        missing_df = missing_df[missing_df["Missing Count"] > 0]

        if missing_df.empty:
            st.success("🎉 No missing values found in your dataset!")
        else:
            c1, c2 = st.columns([1, 2])
            with c1:
                st.dataframe(missing_df, use_container_width=True)
            with c2:
                option = st.selectbox(
                    "Handle missing values",
                    [
                        "Select an option...",
                        "Drop missing rows",
                        "Fill with zero (0)",
                        "Fill with mean",
                        "Fill with median",
                        "Fill with mode",
                        "Forward fill (ffill)",
                        "Backward fill (bfill)",
                        "Remove completely blank rows"
                    ]
                )

                if st.button("Apply Cleaning", type="primary"):
                    if option == "Drop missing rows":
                        st.session_state.df = df.dropna()
                    elif option == "Fill with zero (0)":
                        st.session_state.df = df.fillna(0)
                    elif option == "Fill with mean":
                        numeric_cols = df.select_dtypes(include="number").columns
                        st.session_state.df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
                    elif option == "Fill with median":
                        numeric_cols = df.select_dtypes(include="number").columns
                        st.session_state.df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
                    elif option == "Fill with mode":
                        st.session_state.df = df.fillna(df.mode().iloc[0])
                    elif option == "Forward fill (ffill)":
                        st.session_state.df = df.ffill()
                    elif option == "Backward fill (bfill)":
                        st.session_state.df = df.bfill()
                    elif option == "Remove completely blank rows":
                        st.session_state.df = df.dropna(how="all")

                    st.toast("Data updated successfully!", icon="✅")
                    st.rerun()


    with tab_charts:
        numeric_cols = df.select_dtypes(include="number").columns.tolist()

        if not numeric_cols:
            st.warning("No numerical columns found in this dataset to plot.")
        else:
            st.subheader("1D Distributions")
            c1, c2 = st.columns(2)

            with c1:
                hist_col = st.selectbox("Histogram Column", numeric_cols, key="hist_select")
                fig_hist = px.histogram(
                    df, x=hist_col, 
                    title=f"Distribution of {hist_col}",
                    marginal="rug",
                    template="plotly_white"
                )
                st.plotly_chart(fig_hist, use_container_width=True)

            with c2:
                box_col = st.selectbox("Boxplot Column", numeric_cols, key="box_select")
                fig_box = px.box(
                    df, y=box_col, 
                    title=f"Boxplot of {box_col}",
                    template="plotly_white"
                )
                st.plotly_chart(fig_box, use_container_width=True)

            st.markdown("---")
            st.subheader("Relationships & Trends")
            
            c3, c4 = st.columns(2)

            with c3:
                line_col = st.selectbox("Line Chart Column", numeric_cols, key="line_select")
                fig_line = px.line(
                    df, y=line_col, 
                    title=f"Line Trend of {line_col}",
                    template="plotly_white"
                )
                st.plotly_chart(fig_line, use_container_width=True)

            with c4:
                col_x = st.selectbox("Scatter Plot - X Axis", df.columns, key="scatter_x")
                col_y = st.selectbox("Scatter Plot - Y Axis", numeric_cols, key="scatter_y")
                fig_scatter = px.scatter(
                    df, x=col_x, y=col_y, 
                    title=f"{col_y} vs {col_x}",
                    template="plotly_white"
                )
                st.plotly_chart(fig_scatter, use_container_width=True)

else:

    st.info("👈 Please upload a CSV file in the sidebar to get started.")