from urllib import response
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from supabase import create_client
from datetime import datetime, timedelta
import backend as bk
import time


SUPABASE_URL="YOUR_URL"
SUPABASE_KEY="YOUR_KEY"


# Create client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)



# -------------------- LOAD CATEGORY & VENDOR --------------------
st.header(':blue[News] Sentiment Monitoring System')


cat=pd.DataFrame(supabase.table('vendor list').select('*').execute().data)
df = pd.DataFrame(supabase.table("students").select("*").execute().data)

categories = cat['Category'].unique().tolist()
category = st.selectbox('Select Category', categories)

cat = cat[cat['Category'] == category]
vendors = cat['Vendor Name'].unique().tolist()
vendor = st.selectbox("Select Vendor Name", vendors)


tab1, tab2 = st.tabs(["Analysis", "collection"])


with tab1:

    # -------------------- LOAD MAIN DATA --------------------


    
    d = st.date_input("Select start date", value=None)

    df['Time'] = pd.to_datetime(df['Time'])
    df_vendor = df[df['Name'] == vendor]

    time_valu = sorted(df_vendor['Time'].dt.date.dropna().unique())

    if d is not None:
        time_values = [i for i in time_valu if i > d]
    else:
        time_values = time_valu

    time_options = ["Select All"] + time_values

    selected = st.multiselect(
        "Select Date(s)",
        time_options,
        default=["Select All"]
    )

    # Apply filtering
    if "Select All" in selected or not selected:
        data = df_vendor
    else:
        data = df_vendor[df_vendor['Time'].isin(selected)]

    # -------------------- TABLE VIEW --------------------

    with st.expander("See explanation"):
        st.dataframe(
            data,
            height=400,
            use_container_width=True,
            column_config={
                "Link": st.column_config.LinkColumn("App URL"),
                "Time": st.column_config.DateColumn("Date"),
                "Score": st.column_config.NumberColumn("Score", format="%.2f"),
            },
            hide_index=True,
        )

    # -------------------- MINI PIE FUNCTION --------------------

    def mini_pie(value):
        value = max(-1, min(1, value))

        obtained = (value + 1) / 2
        remaining = 1 - obtained

        if value < -0.5:
            main_color = "#F44336"   # red
        elif value < 0:
            main_color = "#FF9800"   # orange
        elif value < 0.5:
            main_color = "#FFEB3B"   # yellow
        else:
            main_color = "#4CAF50"   # green

        fig, ax = plt.subplots(figsize=(0.6, 0.6))

        ax.pie(
            [obtained, remaining],
            colors=[main_color, "#E0E0E0"],
            startangle=90,
            counterclock=False,
            wedgeprops={"width": 0.4}
        )

        ax.text(0, 0, f"{value:.2f}", ha="center", va="center", fontsize=4, fontweight="bold")
        ax.set(aspect="equal")
        ax.axis("off")

        st.pyplot(fig)

    # -------------------- CARD VIEW (ONE CONTAINER PER ROW) --------------------

    for Text, Time, Link, Score, Result in zip(
        data['Text'],
        data['Time'],
        data['Link'],
        data['Score'],
        data['Result']
    ):
        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            # -------- LEFT --------
            with col1:
                st.markdown("### Text")
                st.write(Text)

                subcol1, subcol2 = st.columns(2)
                with subcol1:
                    #Time = datetime.fromisoformat(Time)
                    st.markdown(f"**Date:** {Time.date()}")
                with subcol2:
                    st.link_button("🔗 Link", Link)

            # -------- RIGHT --------
            with col2:
                st.markdown("### Analysis")
                st.markdown(f"**Score:** `{Score}`")
                mini_pie(Score)
                st.markdown(f"**Result:** `{Result}`")


def store_data(result_data, name):

    result_data['Name'] = [name] * len(result_data)

    final_sheet = result_data[
        ['Name', 'Text', 'Time', 'Link', 'analysis text', 'Score', 'Result']
    ].copy()

    # 🔥 Convert ALL datetime columns to string
    for col in final_sheet.columns:
        if pd.api.types.is_datetime64_any_dtype(final_sheet[col]):
            final_sheet[col] = final_sheet[col].astype(str)

    data_to_insert = final_sheet.to_dict(orient="records")

    if not data_to_insert:
        print("No data to insert.")
        return

    response = supabase.table("students").insert(data_to_insert).execute()

    print("Inserted Data:", response.data)




def collect(name):
    url=bk.vendor_name_(name)
    data=bk.collect_ray_data(url)
    selected_data=bk.selecting_data(data)
    selected_data['Time'] = pd.to_datetime(selected_data['Time'])
    filtered = selected_data[selected_data['Time'].dt.date.isin(pending_dates)]
    inner_data=bk.inner_data_(filtered)
    relavent_data=bk.topic_related_text_extraction(inner_data)
    final_data=bk.final_analysis(relavent_data)
    #final_data_to_store=duplicate_removal(final_data)
    store_data(final_data, name)
    print(f"Data stored for vendor: {name}")




with tab2:
    df_vendor = df[df['Name'] == vendor]
    time_value = sorted(df_vendor['Time'].dropna().unique().tolist())[-1]
    time_value = pd.to_datetime(time_value)
    pending_time = datetime.now() - time_value
    days = pending_time.days
    pending_dates = [
        (datetime.now() - timedelta(days=i)).date()
        for i in range(days + 1)
    ][::-1]
    
    st.write("Pending Dates:")
    st.write(pending_dates)
    if st.button("Collect Data"):
        with st.spinner("Collecting data..."):
            collect(vendor)
        st.success("Data collection complete!")


